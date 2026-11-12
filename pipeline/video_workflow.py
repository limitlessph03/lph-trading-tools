"""NotebookLM instructional video processing, staging preview, and Firebase Storage publishing.

Workflow:
1. `stage`: detects MP4 drops in `video_incoming/<product-id>/`, validates container/streams/duration/
   resolution/size via ffmpeg, extracts sharpest representative poster thumbnail via Pillow, checks
   for duplicate content in Firebase Storage (read-only), and stages `video_manifest.json`,
   `tools.preview.json`, and `VIDEO_RELEASE_REPORT.md` without altering production `tools.json`.
2. `approve`: enforces validation + runtime/visual approval gate, uploads versioned MP4 & poster
   to Firebase Storage (`lph-quant-engine-staging.firebasestorage.app`), verifies HTTP playback
   reachability before touching production links, backs up previous metadata/video URLs for
   rollback, updates `tools.json`, regenerates per-tool docs, and archives processed files.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
import uuid
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Callable

from PIL import Image, ImageStat

from .generate_docs import generate_single_tool_documentation

DEFAULT_FIREBASE_PROJECT = "lph-quant-engine-staging"
DEFAULT_STORAGE_BUCKET = "lph-quant-engine-staging.firebasestorage.app"
MAX_VIDEO_BYTES = 250 * 1024 * 1024  # Matches storage.rules 250 MB video limit
MIN_DURATION_SECONDS = 5.0
MIN_WIDTH = 640
MIN_HEIGHT = 360
_IGNORED_FILES = {"readme.md", ".gitkeep", "thumbs.db", ".ds_store"}
_VIDEO_EXTS = {".mp4"}


@dataclass
class VideoMetadata:
    """Validated technical metadata extracted from an incoming MP4 file."""

    filename: str
    file_size_bytes: int
    file_size_label: str
    sha256: str
    md5_hex: str
    duration_seconds: float
    duration_formatted: str
    width: int
    height: int
    video_codec: str
    audio_codec: str
    fps: float
    bitrate_kbps: int
    data_incomplete: bool


def find_ffmpeg_binary() -> Path | None:
    """Locate ffmpeg executable via LPH_FFMPEG_BIN, PATH, or local CapCut installation."""
    env_bin = os.environ.get("LPH_FFMPEG_BIN")
    if env_bin and Path(env_bin).is_file():
        return Path(env_bin)

    which_bin = shutil.which("ffmpeg")
    if which_bin:
        return Path(which_bin)

    local_app = os.environ.get("LOCALAPPDATA")
    if local_app:
        capcut_root = Path(local_app) / "CapCut" / "Apps"
        if capcut_root.is_dir():
            candidates = sorted(capcut_root.glob("*/ffmpeg.exe"), reverse=True)
            if candidates:
                return candidates[0]
    return None


def _format_video_size(num_bytes: int) -> str:
    if num_bytes >= 1024 * 1024:
        return f"{num_bytes / (1024 * 1024):.1f} MB"
    return f"{max(1, round(num_bytes / 1024))} KB"


def _format_duration(seconds: float) -> str:
    total = max(0, int(round(seconds)))
    hrs, rem = divmod(total, 3600)
    mins, secs = divmod(rem, 60)
    if hrs:
        return f"{hrs}:{mins:02d}:{secs:02d}"
    return f"{mins}:{secs:02d}"


def _slugify_version(raw: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", (raw or "v1").lower()).strip("-")
    return slug or "v1"


def _compute_hashes(path: Path) -> tuple[str, str]:
    sha = hashlib.sha256()
    md5 = hashlib.md5()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            sha.update(chunk)
            md5.update(chunk)
    return sha.hexdigest(), md5.hexdigest()


def probe_mp4_metadata(video_path: Path, ffmpeg_bin: Path | None = None) -> VideoMetadata:
    """Inspect MP4 container, duration, resolution, codecs, and integrity via ffmpeg."""
    if not video_path.is_file():
        raise FileNotFoundError(f"Video file not found: {video_path}")

    size_bytes = video_path.stat().st_size
    if size_bytes <= 0:
        raise ValueError(f"Video file is empty (0 bytes): {video_path.name}")

    # Verify ISO BMFF MP4 box header (`ftyp`) quickly before invoking ffmpeg
    with video_path.open("rb") as fh:
        header = fh.read(16)
    if len(header) < 12 or header[4:8] != b"ftyp":
        raise ValueError(f"Invalid MP4 container header in {video_path.name}")

    ff = ffmpeg_bin or find_ffmpeg_binary()
    if ff is None:
        raise RuntimeError(
            "ffmpeg executable not found in PATH, LPH_FFMPEG_BIN, or local CapCut Apps folder."
        )

    proc = subprocess.run(
        [str(ff), "-hide_banner", "-i", str(video_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
    )
    info = proc.stderr + "\n" + proc.stdout

    dur_match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", info)
    if not dur_match:
        raise ValueError(f"Could not parse Duration from ffmpeg output for {video_path.name}")
    duration_sec = (
        int(dur_match.group(1)) * 3600
        + int(dur_match.group(2)) * 60
        + float(dur_match.group(3))
    )

    br_match = re.search(r"bitrate:\s*(\d+)\s*kb/s", info, flags=re.IGNORECASE)
    bitrate_kbps = int(br_match.group(1)) if br_match else 0

    vid_match = re.search(
        r"Stream\s+#\d+:\d+.*?Video:\s*([A-Za-z0-9_]+).*?,\s*(\d{2,5})x(\d{2,5})\b",
        info,
    )
    if not vid_match:
        raise ValueError(f"No valid video stream detected inside {video_path.name}")
    video_codec = vid_match.group(1).lower()
    width = int(vid_match.group(2))
    height = int(vid_match.group(3))

    fps_match = re.search(r"(\d+(?:\.\d+)?)\s*fps\b", info)
    fps = float(fps_match.group(1)) if fps_match else 0.0

    aud_match = re.search(r"Stream\s+#\d+:\d+.*?Audio:\s*([A-Za-z0-9_]+)", info)
    audio_codec = aud_match.group(1).lower() if aud_match else "none"

    incomplete = "mp4_data_incomplete: true" in info.lower()
    sha_hex, md5_hex = _compute_hashes(video_path)

    return VideoMetadata(
        filename=video_path.name,
        file_size_bytes=size_bytes,
        file_size_label=_format_video_size(size_bytes),
        sha256=sha_hex,
        md5_hex=md5_hex,
        duration_seconds=round(duration_sec, 2),
        duration_formatted=_format_duration(duration_sec),
        width=width,
        height=height,
        video_codec=video_codec,
        audio_codec=audio_codec,
        fps=fps,
        bitrate_kbps=bitrate_kbps,
        data_incomplete=incomplete,
    )


def extract_best_thumbnail(
    video_path: Path,
    out_poster_path: Path,
    duration_seconds: float,
    ffmpeg_bin: Path | None = None,
) -> Path:
    """Extract candidate frames from early/mid video and save the sharpest 16:9 JPEG poster."""
    ff = ffmpeg_bin or find_ffmpeg_binary()
    if ff is None:
        raise RuntimeError("ffmpeg executable not found for thumbnail extraction.")

    out_poster_path.parent.mkdir(parents=True, exist_ok=True)
    # Sample informative points past potential fade-in intro (~15%, 35%, 60%)
    fractions = (0.15, 0.35, 0.60)
    sample_times = [max(1.0, min(duration_seconds - 1.0, round(duration_seconds * f, 2))) for f in fractions]
    if duration_seconds <= 3.0:
        sample_times = [0.5]

    best_score = -1.0
    best_img: Image.Image | None = None

    with tempfile.TemporaryDirectory(prefix="lph_thumb_") as td:
        for idx, ts in enumerate(sample_times):
            tmp_jpg = Path(td) / f"frame_{idx}.jpg"
            subprocess.run(
                [
                    str(ff),
                    "-y",
                    "-ss",
                    str(ts),
                    "-i",
                    str(video_path),
                    "-frames:v",
                    "1",
                    "-update",
                    "1",
                    "-q:v",
                    "2",
                    str(tmp_jpg),
                ],
                capture_output=True,
                timeout=30,
            )
            if not tmp_jpg.is_file() or tmp_jpg.stat().st_size == 0:
                continue
            with Image.open(tmp_jpg) as im:
                rgb = im.convert("RGB")
                # Prefer frames with high tonal/visual detail over flat/blank title screens
                stat = ImageStat.Stat(rgb.convert("L"))
                stddev = stat.stddev[0]
                mean = stat.mean[0]
                # Penalize near-black or blown-out white frames cleanly
                brightness_bonus = 1.0 if 25.0 <= mean <= 230.0 else 0.4
                score = stddev * brightness_bonus
                if score > best_score:
                    best_score = score
                    best_img = rgb.copy()

    if best_img is None:
        raise RuntimeError(f"Failed to extract any video frames from {video_path.name}")

    best_img.thumbnail((1280, 720), Image.Resampling.LANCZOS)
    best_img.save(out_poster_path, format="JPEG", quality=88, optimize=True)
    return out_poster_path


_VIDEO_NAME_HINTS: tuple[tuple[tuple[str, ...], str], ...] = (
    (("institutional_zones", "institutional zones"), "lph-institutional-zones"),
    (("probability_suite", "probabilitysuite", "extension_probability"), "lph-extension-probability-map"),
    (("gold_retrace", "goldretrace"), "lph-gold-retrace-probability"),
    (("trendfib", "trend_fib"), "lph-trendfib-volume-confluence"),
    (("macrotechnical", "macro-technical", "macro_technical", "multiscanner", "fade_context"), "lph-macro-technical-multiscanner"),
    (("paxg", "orderbook"), "lph-paxg-orderbook-dashboard"),
    (("hedge_guard", "hedgeguard", "hedge guard", "computational_hedge"), "lph-computational-hedge-guard"),
    (("install_guide", "installation", "mt4___mt5_install"), "universal-mt4-mt5-installation"),
)

_VIRTUAL_GUIDE_PRODUCTS: dict[str, dict[str, str]] = {
    "universal-mt4-mt5-installation": {
        "name": "Universal MT4 & MT5 Installation Guide",
        "version": "Universal Guide v1.0",
    }
}


def identify_video_product(filename: str) -> str | None:
    """Resolve an incoming MP4 filename to a known catalog or universal guide ID."""
    low = filename.lower()
    for tokens, pid in _VIDEO_NAME_HINTS:
        if any(tok in low for tok in tokens):
            return pid
    return None


def discover_video_incoming(repo_root: Path) -> tuple[dict[str, Path], list[str]]:
    """Scan `video_incoming/<product-id>/` subfolders AND flat `video_incoming/*.mp4` files.

    Returns `(found_mp4s_by_product, missing_or_empty_notes)` without altering original files.
    """
    vid_root = repo_root / "video_incoming"
    found: dict[str, Path] = {}
    notes: list[str] = []
    if not vid_root.is_dir():
        return found, notes

    # 1. Subfolders `video_incoming/<product-id>/`
    for child in sorted(vid_root.iterdir()):
        if not child.is_dir() or child.name == "_processed" or child.name.startswith("."):
            continue
        pid = child.name
        mp4s = sorted(
            p for p in child.iterdir()
            if p.is_file() and p.suffix.lower() in _VIDEO_EXTS and p.name.lower() not in _IGNORED_FILES
        )
        if not mp4s:
            notes.append(f"Folder `video_incoming/{pid}/` exists but contains no `.mp4` file.")
            continue
        if len(mp4s) > 1:
            notes.append(
                f"Folder `video_incoming/{pid}/` has {len(mp4s)} MP4 files; staging newest `{mp4s[-1].name}`."
            )
        mp4s.sort(key=lambda p: (p.stat().st_mtime, p.name))
        found[pid] = mp4s[-1]

    # 2. Flat `video_incoming/*.mp4` files
    for fp in sorted(vid_root.iterdir()):
        if not fp.is_file() or fp.suffix.lower() not in _VIDEO_EXTS or fp.name.lower() in _IGNORED_FILES:
            continue
        pid = identify_video_product(fp.name)
        if not pid:
            notes.append(f"Unmatched MP4 in `video_incoming/`: `{fp.name}` (move to `video_incoming/<product-id>/`).")
            continue
        if pid in found:
            notes.append(f"Flat MP4 `{fp.name}` skipped because `{found[pid].name}` is already staged for `{pid}`.")
            continue
        found[pid] = fp

    return found, notes


def _build_firebase_download_url(bucket: str, object_path: str, token: str) -> str:
    encoded = urllib.parse.quote(object_path, safe="")
    return f"https://firebasestorage.googleapis.com/v0/b/{bucket}/o/{encoded}?alt=media&token={token}"


def _inspect_existing_remote_object(bucket: str, object_path: str) -> dict[str, Any]:
    """Read-only check whether the exact content-addressed object already exists in Firebase Storage."""
    gs_uri = f"gs://{bucket}/{object_path}"
    gcloud_bin = shutil.which("gcloud")
    if not gcloud_bin:
        return {"exists": False, "checked": False, "reason": "gcloud CLI not on PATH"}

    proc = subprocess.run(
        [gcloud_bin, "storage", "ls", "-L", gs_uri],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=20,
    )
    if proc.returncode != 0:
        return {"exists": False, "checked": True, "gs_uri": gs_uri}

    token_m = re.search(r'"firebaseStorageDownloadTokens":\s*"([^"]+)"', proc.stdout)
    len_m = re.search(r"Content-Length:\s*(\d+)", proc.stdout)
    return {
        "exists": True,
        "checked": True,
        "gs_uri": gs_uri,
        "content_length": int(len_m.group(1)) if len_m else None,
        "token": token_m.group(1) if token_m else None,
    }


def _default_firebase_uploader(
    local_file: Path,
    bucket: str,
    object_path: str,
    content_type: str,
    expected_sha256: str,
) -> dict[str, Any]:
    """Upload one file to Firebase Storage using active gcloud session + deterministic token.

    Skips redundant uploads if the exact hash-addressed object already exists remotely.
    Verifies HTTP playback/download reachability before returning the public URL.
    """
    existing = _inspect_existing_remote_object(bucket, object_path)
    if existing.get("exists") and existing.get("token"):
        url = _build_firebase_download_url(bucket, object_path, existing["token"])
        _verify_remote_http_media(url)
        return {
            "uploaded": False,
            "deduplicated": True,
            "gs_uri": existing["gs_uri"],
            "public_url": url,
            "sha256": expected_sha256,
        }

    gcloud_bin = shutil.which("gcloud")
    if not gcloud_bin:
        raise RuntimeError("gcloud CLI not found; authenticate `gcloud auth login` before publishing video.")

    token = str(uuid.uuid5(uuid.NAMESPACE_URL, f"{bucket}/{object_path}/{expected_sha256}"))
    gs_uri = f"gs://{bucket}/{object_path}"
    cmd = [
        gcloud_bin,
        "storage",
        "cp",
        str(local_file),
        gs_uri,
        f"--content-type={content_type}",
        "--content-disposition=inline",
        "--cache-control=public, max-age=31536000, immutable",
        f"--custom-metadata=firebaseStorageDownloadTokens={token},sha256={expected_sha256}",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    if proc.returncode != 0:
        raise RuntimeError(
            f"Firebase Storage upload failed for {local_file.name}: {proc.stderr.strip() or proc.stdout.strip()}"
        )

    url = _build_firebase_download_url(bucket, object_path, token)
    _verify_remote_http_media(url)
    return {
        "uploaded": True,
        "deduplicated": False,
        "gs_uri": gs_uri,
        "public_url": url,
        "sha256": expected_sha256,
    }


def _verify_remote_http_media(url: str) -> None:
    """Confirm uploaded media responds HTTP 200/206 on a byte-range request before updating tools.json."""
    req = urllib.request.Request(url, headers={"Range": "bytes=0-1023"}, method="GET")
    with urllib.request.urlopen(req, timeout=20) as resp:
        if resp.status not in (200, 206):
            raise RuntimeError(f"Uploaded media check failed with HTTP {resp.status} for {url}")
        data = resp.read(16)
        if not data:
            raise RuntimeError(f"Uploaded media returned empty payload for {url}")


UploaderFn = Callable[[Path, str, str, str, str], dict[str, Any]]


def _render_video_report(manifest: dict[str, Any]) -> str:
    vm = manifest.get("video_metadata") or {}
    lines = [
        f"# Video Release Report — `{manifest['product_id']}`",
        "",
        f"- **Generated (UTC):** `{manifest['generated_utc']}`",
        f"- **Status:** `{manifest['status']}`",
        f"- **Tool Name / Version:** `{manifest['tool_name']}` (`{manifest['tool_version']}`)",
        f"- **Source MP4:** `{manifest['incoming_video_rel']}`",
        f"- **SHA-256:** `{vm.get('sha256', '')}`",
        "",
        "## Validation Checks",
        "",
        "| Check | Result | Details |",
        "| :--- | :--- | :--- |",
        f"| Product Association | `{manifest['product_gate']}` | Mapped `video_incoming/{manifest['product_id']}/` -> `{manifest['tool_name']}` ({manifest['tool_version']}) |",
        f"| Container & Streams | `{manifest['validation_gate']}` | {vm.get('video_codec', '?')} {vm.get('width', 0)}x{vm.get('height', 0)}, {vm.get('fps', 0)} fps, audio `{vm.get('audio_codec', '?')}` |",
        f"| Duration & File Size | `{manifest['size_duration_gate']}` | {vm.get('duration_formatted', '?')} ({vm.get('duration_seconds', 0)}s), {vm.get('file_size_label', '?')} ({vm.get('file_size_bytes', 0):,} bytes) |",
        f"| Poster Thumbnail | `{manifest['thumbnail_gate']}` | `{manifest['staged_poster_rel']}` |",
        f"| Duplicate Hash Check | `{manifest['dedup_gate']}` | {manifest['dedup_summary']} |",
        f"| Firebase Upload State | `{manifest['upload_gate']}` | Target `{manifest['firebase_video_gs_uri']}` |",
        f"| Publication Gate | `{manifest['publication_gate']}` | {manifest.get('approval_note') or 'Awaiting explicit approval'} |",
        "",
    ]

    if manifest["blockers"]:
        lines.extend(["## Blockers", ""])
        for b in manifest["blockers"]:
            lines.append(f"- **BLOCKER:** {b}")
        lines.append("")

    if manifest["warnings"]:
        lines.extend(["## Warnings", ""])
        for w in manifest["warnings"]:
            lines.append(f"- {w}")
        lines.append("")

    lines.extend([
        "## Preview & Storage Plan",
        "",
        f"- **Local Preview URL (when serving repo root):** `{manifest['preview_url']}`",
        f"- **Staged Preview Registry:** `{manifest['staged_tools_preview_rel']}`",
        f"- **Firebase Storage Video Path:** `{manifest['firebase_video_gs_uri']}`",
        f"- **Firebase Storage Poster Path:** `{manifest['firebase_poster_gs_uri']}`",
        "",
    ])

    if manifest["status"] == "APPROVED_VIDEO_PUBLISHED":
        lines.extend([
            "## Published & Verified",
            "",
            f"- Approved by: `{manifest['approved_by']}` at `{manifest['approved_utc']}`",
            f"- Verification Note: `{manifest['approval_note']}`",
            f"- Backup Snapshot: `{manifest['backup_dir_rel']}`",
            f"- Archived Video File: `{manifest['archived_video_rel']}`",
            "",
            "Deploy updated website metadata (`tools.json` + docs) to production when ready:",
            "```powershell",
            f"git add tools.json docs/ && git commit -m \"Publish tutorial video for {manifest['product_id']} ({manifest['video_version_tag']})\" && git push origin main",
            "```",
        ])
    else:
        lines.extend([
            "## Next Manual Action (Approval Gate)",
            "",
            "1. Preview locally (`python -m http.server 8765` then open the preview URL above) to inspect the **Watch Tutorial** button, thumbnail poster, and responsive video playback.",
            "2. Run the explicit approval gate command to upload to Firebase Storage, verify playback, and update `tools.json`:",
            "```powershell",
            (
                f"python -m pipeline.video_workflow approve --product {manifest['product_id']} "
                f"--approved-by \"<your-name>\" "
                f"--note \"Verified preview UI, poster frame, and audio/video sync\""
            ),
            "```",
        ])
    lines.append("")
    return "\n".join(lines)


def stage_video_releases(
    repo_root: Path,
    *,
    product_filter: str | None = None,
    bucket: str = DEFAULT_STORAGE_BUCKET,
    check_remote_dedup: bool = True,
    ffmpeg_bin: Path | None = None,
) -> dict[str, Any]:
    """Validate `video_incoming/<product-id>/` MP4s, extract posters, and stage website preview."""
    found_mp4s, folder_notes = discover_video_incoming(repo_root)
    if product_filter:
        found_mp4s = {k: v for k, v in found_mp4s.items() if k == product_filter}

    tools_list = json.loads((repo_root / "tools.json").read_text(encoding="utf-8"))
    tools_by_id: dict[str, dict[str, Any]] = {t["id"]: t for t in tools_list}

    staging_root = repo_root / "staging"
    staging_root.mkdir(parents=True, exist_ok=True)
    manifests: list[dict[str, Any]] = []

    for pid, mp4_path in sorted(found_mp4s.items()):
        stage_video_dir = staging_root / pid / "video"
        if stage_video_dir.exists():
            shutil.rmtree(stage_video_dir)
        stage_video_dir.mkdir(parents=True, exist_ok=True)

        blockers: list[str] = []
        warnings: list[str] = []
        tool_entry = tools_by_id.get(pid)
        virtual_entry = _VIRTUAL_GUIDE_PRODUCTS.get(pid)
        if tool_entry is None and virtual_entry is None:
            blockers.append(f"Unknown product ID `{pid}` — not registered in `tools.json`.")
            tool_name = pid
            tool_version = "unknown"
        elif tool_entry is not None:
            tool_name = tool_entry.get("name", pid)
            tool_version = tool_entry.get("version", "v1")
        else:
            tool_name = virtual_entry["name"]
            tool_version = virtual_entry["version"]

        # Validate MP4 integrity, codec, resolution, duration, and size
        vm: VideoMetadata | None = None
        try:
            vm = probe_mp4_metadata(mp4_path, ffmpeg_bin=ffmpeg_bin)
        except Exception as exc:
            blockers.append(f"Video validation failed: {exc}")

        poster_filename = f"{mp4_path.stem}_poster.jpg"
        staged_poster = stage_video_dir / poster_filename
        thumb_gate = "FAILED"
        if vm is not None:
            if vm.file_size_bytes > MAX_VIDEO_BYTES:
                blockers.append(
                    f"File size {vm.file_size_label} exceeds Firebase Storage rule max (250 MB)."
                )
            if vm.duration_seconds < MIN_DURATION_SECONDS:
                blockers.append(
                    f"Duration {vm.duration_seconds}s is below minimum {MIN_DURATION_SECONDS}s."
                )
            if vm.width < MIN_WIDTH or vm.height < MIN_HEIGHT:
                blockers.append(
                    f"Resolution {vm.width}x{vm.height} is below minimum {MIN_WIDTH}x{MIN_HEIGHT}."
                )
            elif vm.width < 1280 or vm.height < 720:
                warnings.append(f"Video resolution is {vm.width}x{vm.height} (below 720p HD).")
            if vm.data_incomplete:
                blockers.append("MP4 reports `mp4_data_incomplete: true`. Re-export video cleanly.")
            if vm.audio_codec == "none":
                warnings.append("No audio stream detected in MP4.")

            try:
                extract_best_thumbnail(
                    mp4_path,
                    staged_poster,
                    duration_seconds=vm.duration_seconds,
                    ffmpeg_bin=ffmpeg_bin,
                )
                thumb_gate = "PASSED"
            except Exception as exc:
                blockers.append(f"Thumbnail generation failed: {exc}")

        ver_match = re.search(r"_(v\d+(?:[._]\d+)*)\b", mp4_path.stem, flags=re.IGNORECASE)
        video_ver_tag = ver_match.group(1) if ver_match else "v1"
        version_slug = _slugify_version(f"{tool_version}-{video_ver_tag}")
        hash12 = vm.sha256[:12] if vm else "unverified"

        video_obj_path = f"tool_tutorials/{pid}/{version_slug}/{hash12}_{mp4_path.name}"
        poster_obj_path = f"tool_tutorials/{pid}/{version_slug}/{hash12}_{poster_filename}"
        video_gs_uri = f"gs://{bucket}/{video_obj_path}"
        poster_gs_uri = f"gs://{bucket}/{poster_obj_path}"

        if check_remote_dedup and vm is not None:
            dedup = _inspect_existing_remote_object(bucket, video_obj_path)
            if dedup.get("exists"):
                dedup_gate = "ALREADY_UPLOADED"
                dedup_summary = f"Matching hash already present at `{video_gs_uri}` (upload will deduplicate)"
            elif dedup.get("checked"):
                dedup_gate = "NEW_UPLOAD_READY"
                dedup_summary = f"New hash `{hash12}` queued for Firebase Storage"
            else:
                dedup_gate = "LOCAL_CHECK_ONLY"
                dedup_summary = dedup.get("reason", "Skipped remote check")
        else:
            dedup_gate = "LOCAL_CHECK_ONLY"
            dedup_summary = "Dry-run local hash check completed"

        # Prepare local preview tools JSON overlay (keeps production `tools.json` untouched)
        rel_video_from_root = "./" + str(mp4_path.relative_to(repo_root)).replace("\\", "/")
        rel_poster_from_root = f"./staging/{pid}/video/{poster_filename}"
        tutorial_preview = {
            "url": rel_video_from_root,
            "posterUrl": rel_poster_from_root,
            "title": f"{tool_name} Walkthrough",
            "durationSeconds": vm.duration_seconds if vm else 0,
            "durationFormatted": vm.duration_formatted if vm else "",
            "resolution": f"{vm.width}x{vm.height}" if vm else "",
            "fileSizeLabel": vm.file_size_label if vm else "",
            "fileSizeBytes": vm.file_size_bytes if vm else 0,
            "versionTag": video_ver_tag,
            "toolVersion": tool_version,
            "sha256": vm.sha256 if vm else "",
            "storagePath": video_gs_uri,
            "updated": date.today().isoformat(),
        }

        preview_registry = []
        for item in tools_list:
            clone = dict(item)
            if clone.get("id") == pid:
                clone["tutorialVideo"] = tutorial_preview
            preview_registry.append(clone)

        staged_preview_json = stage_video_dir / "tools.preview.json"
        staged_preview_json.write_text(json.dumps(preview_registry, indent=2) + "\n", encoding="utf-8")

        status = "BLOCKED_FIX_REQUIRED" if blockers else "STAGED_AWAITING_APPROVAL"
        manifest: dict[str, Any] = {
            "product_id": pid,
            "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "status": status,
            "tool_name": tool_name,
            "tool_version": tool_version,
            "video_version_tag": video_ver_tag,
            "incoming_video_rel": str(mp4_path.relative_to(repo_root)).replace("\\", "/"),
            "video_metadata": vm.__dict__ if vm else {},
            "product_gate": "PASSED" if (tool_entry is not None or virtual_entry is not None) else "FAILED",
            "validation_gate": "FAILED" if (vm is None or vm.data_incomplete) else "PASSED",
            "size_duration_gate": "PASSED" if not [b for b in blockers if "size" in b.lower() or "duration" in b.lower() or "resolution" in b.lower()] else "FAILED",
            "thumbnail_gate": thumb_gate,
            "dedup_gate": dedup_gate,
            "dedup_summary": dedup_summary,
            "upload_gate": "DRY_RUN_NOT_UPLOADED",
            "publication_gate": "PENDING_EXPLICIT_APPROVAL",
            "approval_note": "",
            "firebase_bucket": bucket,
            "firebase_video_object": video_obj_path,
            "firebase_poster_object": poster_obj_path,
            "firebase_video_gs_uri": video_gs_uri,
            "firebase_poster_gs_uri": poster_gs_uri,
            "staged_poster_rel": f"staging/{pid}/video/{poster_filename}",
            "staged_tools_preview_rel": f"staging/{pid}/video/tools.preview.json",
            "preview_url": f"http://127.0.0.1:8765/download.html?tool={pid}&preview=staged",
            "staged_tutorial_metadata": tutorial_preview,
            "blockers": blockers,
            "warnings": warnings,
        }

        report_md = _render_video_report(manifest)
        (stage_video_dir / "video_manifest.json").write_text(
            json.dumps(manifest, indent=2), encoding="utf-8"
        )
        (stage_video_dir / "VIDEO_RELEASE_REPORT.md").write_text(report_md, encoding="utf-8")
        (staging_root / "LATEST_VIDEO_RELEASE_REPORT.md").write_text(report_md, encoding="utf-8")
        manifests.append(manifest)

    # Write combined batch preview registry (keeping branded `imageUrl` untouched!)
    staged_videos_by_id = {
        m["product_id"]: m["staged_tutorial_metadata"]
        for m in manifests
        if not m.get("blockers")
    }
    batch_registry = []
    for item in tools_list:
        clone = dict(item)
        if clone.get("id") in staged_videos_by_id:
            clone["tutorialVideo"] = staged_videos_by_id[clone["id"]]
        batch_registry.append(clone)
    (staging_root / "tools.batch.preview.json").write_text(
        json.dumps(batch_registry, indent=2) + "\n", encoding="utf-8"
    )
    guide_meta = staged_videos_by_id.get("universal-mt4-mt5-installation")
    (staging_root / "video_guides.preview.json").write_text(
        json.dumps(
            {"universal-mt4-mt5-installation": guide_meta} if guide_meta else {},
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    return {"manifests": manifests, "missing_notes": folder_notes}


def approve_video_release(
    repo_root: Path,
    product_id: str,
    *,
    approved_by: str,
    note: str,
    uploader: UploaderFn = _default_firebase_uploader,
    dry_run: bool = False,
    deploy_git: bool = False,
) -> dict[str, Any]:
    """Enforce approval gate, upload video+poster to Firebase Storage, verify URLs, and update tools.json."""
    stage_video_dir = repo_root / "staging" / product_id / "video"
    manifest_path = stage_video_dir / "video_manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(
            f"No staged video manifest found at {manifest_path}. Run `python -m pipeline.video_workflow stage` first."
        )

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    errors: list[str] = []
    if manifest.get("blockers"):
        errors.extend(manifest["blockers"])
    if not approved_by.strip():
        errors.append("Approver identity is required via --approved-by.")
    if not note.strip():
        errors.append("Verification note is required via --note.")

    local_mp4 = repo_root / manifest["incoming_video_rel"]
    local_poster = repo_root / manifest["staged_poster_rel"]
    if not local_mp4.is_file():
        errors.append(f"Staged source MP4 missing at {local_mp4}")
    if not local_poster.is_file():
        errors.append(f"Staged poster thumbnail missing at {local_poster}")

    if errors:
        raise ValueError("Video approval gate refused publication:\n- " + "\n- ".join(errors))

    bucket = manifest["firebase_bucket"]
    poster_sha, _ = _compute_hashes(local_poster)
    video_sha = manifest["video_metadata"]["sha256"]

    if dry_run:
        poster_res = {
            "uploaded": False,
            "deduplicated": False,
            "gs_uri": manifest["firebase_poster_gs_uri"],
            "public_url": f"https://firebasestorage.googleapis.com/v0/b/{bucket}/o/dry-run-poster?alt=media",
        }
        video_res = {
            "uploaded": False,
            "deduplicated": False,
            "gs_uri": manifest["firebase_video_gs_uri"],
            "public_url": f"https://firebasestorage.googleapis.com/v0/b/{bucket}/o/dry-run-video?alt=media",
        }
    else:
        # Upload and HTTP-verify poster + video BEFORE modifying `tools.json`
        poster_res = uploader(
            local_poster,
            bucket,
            manifest["firebase_poster_object"],
            "image/jpeg",
            poster_sha,
        )
        video_res = uploader(
            local_mp4,
            bucket,
            manifest["firebase_video_object"],
            "video/mp4",
            video_sha,
        )

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    backup_dir = repo_root / "backups" / f"{ts}_{product_id}_video"
    backup_dir.mkdir(parents=True, exist_ok=True)
    tools_path = repo_root / "tools.json"
    shutil.copy2(tools_path, backup_dir / "tools.json")

    tools_list = json.loads(tools_path.read_text(encoding="utf-8"))
    previous_video_meta = None
    live_tutorial_meta = dict(manifest["staged_tutorial_metadata"])
    live_tutorial_meta["url"] = video_res["public_url"]
    live_tutorial_meta["posterUrl"] = poster_res["public_url"]
    live_tutorial_meta["updated"] = date.today().isoformat()

    updated = False
    for idx, item in enumerate(tools_list):
        if item.get("id") == product_id:
            previous_video_meta = item.get("tutorialVideo")
            new_item = dict(item)
            new_item["tutorialVideo"] = live_tutorial_meta
            tools_list[idx] = new_item
            updated = True
            break

    if updated:
        (backup_dir / "previous_tutorial_video.json").write_text(
            json.dumps(previous_video_meta, indent=2), encoding="utf-8"
        )
        tools_path.write_text(json.dumps(tools_list, indent=2) + "\n", encoding="utf-8")
        # Regenerate documentation for this tool so docs stay synchronized
        generate_single_tool_documentation(repo_root=repo_root, tool_id=product_id, update_index=True)
    elif product_id in _VIRTUAL_GUIDE_PRODUCTS:
        guides_path = repo_root / "video_guides.json"
        existing_guides = json.loads(guides_path.read_text(encoding="utf-8")) if guides_path.is_file() else {}
        previous_video_meta = existing_guides.get(product_id)
        if guides_path.is_file():
            shutil.copy2(guides_path, backup_dir / "video_guides.json")
        (backup_dir / "previous_tutorial_video.json").write_text(
            json.dumps(previous_video_meta, indent=2), encoding="utf-8"
        )
        existing_guides[product_id] = live_tutorial_meta
        guides_path.write_text(json.dumps(existing_guides, indent=2) + "\n", encoding="utf-8")
    else:
        raise KeyError(f"Product ID `{product_id}` not found inside tools.json or virtual guides")

    # Archive processed video (keep dry-run reversible? only move cleanly)
    archived_dir = repo_root / "video_incoming" / "_processed" / f"{ts}_{product_id}"
    archived_dir.mkdir(parents=True, exist_ok=True)
    archived_mp4 = archived_dir / local_mp4.name
    shutil.move(str(local_mp4), str(archived_mp4))

    manifest["status"] = "APPROVED_VIDEO_PUBLISHED" if not dry_run else "APPROVED_DRY_RUN"
    manifest["upload_gate"] = "DRY_RUN_SIMULATED" if dry_run else (
        "DEDUPLICATED" if video_res.get("deduplicated") else "UPLOADED_AND_VERIFIED"
    )
    manifest["publication_gate"] = "VERIFIED"
    manifest["approved_by"] = approved_by.strip()
    manifest["approved_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    manifest["approval_note"] = note.strip()
    manifest["backup_dir_rel"] = str(backup_dir.relative_to(repo_root)).replace("\\", "/")
    manifest["archived_video_rel"] = str(archived_mp4.relative_to(repo_root)).replace("\\", "/")
    manifest["published_tutorial_metadata"] = live_tutorial_meta

    report_md = _render_video_report(manifest)
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    (stage_video_dir / "VIDEO_RELEASE_REPORT.md").write_text(report_md, encoding="utf-8")
    (repo_root / "staging" / "LATEST_VIDEO_RELEASE_REPORT.md").write_text(report_md, encoding="utf-8")

    if deploy_git and not dry_run:
        subprocess.run(["git", "add", "tools.json", "docs/"], cwd=str(repo_root), check=True)
        subprocess.run(
            ["git", "commit", "-m", f"Publish tutorial video for {product_id} ({manifest['video_version_tag']})"],
            cwd=str(repo_root),
            check=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=str(repo_root), check=True)

    return manifest


def _build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Limitless PH NotebookLM video processing & publishing workflow")
    sub = parser.add_subparsers(dest="command", required=True)

    st = sub.add_parser("stage", help="Detect, validate, extract poster, and stage video preview locally.")
    st.add_argument("--product", help="Optional product ID filter under video_incoming/<product-id>/")
    st.add_argument("--bucket", default=DEFAULT_STORAGE_BUCKET, help="Target Firebase Storage bucket")
    st.add_argument("--skip-remote-check", action="store_true", help="Skip read-only Firebase Storage hash lookup")

    ap = sub.add_parser("approve", help="Upload verified video & poster to Firebase Storage and update tools.json.")
    ap.add_argument("--product", required=True, help="Target product ID")
    ap.add_argument("--approved-by", required=True, help="Approver name")
    ap.add_argument("--note", required=True, help="Manual preview / audio-video verification note")
    ap.add_argument("--dry-run", action="store_true", help="Simulate approval without mutating Firebase Storage")
    ap.add_argument("--deploy-git", action="store_true", help="Commit & push tools.json + docs/ to origin/main")
    return parser


def main(argv: list[str] | None = None) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    args = _build_arg_parser().parse_args(argv)

    if args.command == "stage":
        out = stage_video_releases(
            repo_root,
            product_filter=args.product,
            bucket=args.bucket,
            check_remote_dedup=not args.skip_remote_check,
        )
        for note in out["missing_notes"]:
            print(f"[video-stage] NOTICE: {note}")
        if not out["manifests"]:
            print("[video-stage] No MP4 videos found inside video_incoming/.")
            return 0
        has_blockers = False
        for m in out["manifests"]:
            print(f"[video-stage] {m['product_id']}: {m['status']}")
            if m.get("blockers"):
                has_blockers = True
                for b in m["blockers"]:
                    print(f"  - BLOCKER: {b}")
        return 1 if has_blockers else 0

    if args.command == "approve":
        try:
            res = approve_video_release(
                repo_root,
                args.product,
                approved_by=args.approved_by,
                note=args.note,
                dry_run=args.dry_run,
                deploy_git=args.deploy_git,
            )
        except Exception as exc:
            print(f"[video-approve] REFUSED: {exc}", file=sys.stderr)
            return 1
        print(
            f"[video-approve] {res['product_id']}: {res['status']}\n"
            f"  Backup: {res['backup_dir_rel']}\n"
            f"  Archived MP4: {res['archived_video_rel']}\n"
            f"  Report: staging/{res['product_id']}/video/VIDEO_RELEASE_REPORT.md"
        )
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())

