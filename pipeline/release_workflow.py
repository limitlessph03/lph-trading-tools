"""Incoming indicator release workflow: stage -> verify gates -> explicit approve -> promote.

Keeps production archives (`files/`), `tools.json`, `docs/`, and `notebooklm_packages/`
untouched until an incoming update passes dependency inspection, `.set` preset checks,
isolated MetaEditor compilation, runtime verification attestation, and explicit approval.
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
import zipfile
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Callable

from .catalog import (
    MT4_TERMINAL,
    MT5_TERMINAL_A,
    MT5_TERMINAL_B,
    MT5_TERMINAL_C,
    TOOL_SPECS,
)
from .extract_evidence import SourceEvidence, parse_mql_source, parse_set_file, strip_comments
from .generate_docs import generate_single_tool_documentation
from .generate_notebooklm import generate_single_notebooklm_package
from .package_tools import METAEDITOR4, METAEDITOR5, _format_size

# Explicit stem/keyword -> tools.json product ID mapping for flat drops in `incoming/`.
_STEM_PRODUCT_HINTS: tuple[tuple[tuple[str, ...], str], ...] = (
    (("probabilitysuite", "extension_probability_map"), "lph-extension-probability-map"),
    (("macrotechnical", "macrobridge", "fade_context", "multiscanner"), "lph-macro-technical-multiscanner"),
    (("trendfib",), "lph-trendfib-volume-confluence"),
    (("paxg", "orderbook"), "lph-paxg-orderbook-dashboard"),
    (("institutional_zones", "staticprofile", "zones_histogram"), "lph-institutional-zones"),
    (("goldretrace",), "lph-gold-retrace-probability"),
    (("hedge_recovery", "hedge_risk_manager"), "lph-computational-hedge-guard"),
    (("pain_risk", "portfolio_pain", "manual_tradability", "tradability"), "lph-analysis-risk-utilities"),
    (("trademanager", "dynamic_pl_audit", "weekend_open_pending"), "lph-mt5-tools"),
    (("quant_radar", "multipair_quant"), "lph-mt5-indicator-library"),
)

_ROOT_MIRRORS: dict[str, str] = {
    "LPH_MT4_Complete_Suite.zip": "LPH_MT4_Complete_Suite.zip",
    "LPH_MT5_Indicators.zip": "MT5 Indicators.zip",
    "LPH_MT5_Analysis_and_Risk_Utilities.zip": "MT5 EAs.zip",
}

_CANDIDATE_TOKENS = ("candidate", "draft", "beta", "wip", "_rc")
_MT_INDICATOR_EXTS = {".mq4", ".mq5", ".ex4", ".ex5"}
_IGNORED_INCOMING_NAMES = {"readme.md", ".gitkeep", "thumbs.db", ".ds_store"}


@dataclass
class CompileOutcome:
    """Result of compiling a single MQL source file in an isolated MetaEditor sandbox."""

    source_file: str
    platform: str
    compiler_used: str
    compiled_binary: str | None
    errors: int
    warnings: int
    status: str  # PASSED | FAILED | COMPILER_UNAVAILABLE
    log_excerpt: str = ""


CompilerRunner = Callable[[Path, Path, Path, str], CompileOutcome]


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _parse_version_tuple(raw: str) -> tuple[int, ...] | None:
    """Extract numeric version tuple like `(4, 32)` from strings such as `MT5 v4.32` or `v4_31`."""
    matches = re.findall(r"v?(\d+(?:[._]\d+)+)", raw or "", flags=re.IGNORECASE)
    if not matches:
        single = re.search(r"\bv(\d+)\b", raw or "", flags=re.IGNORECASE)
        if single:
            return (int(single.group(1)),)
        return None
    parts = [int(p) for p in re.split(r"[._]", matches[-1])]
    return tuple(parts)


def _compare_versions(new_ver: tuple[int, ...] | None, cur_ver: tuple[int, ...] | None) -> int:
    """Return -1 if new < cur (downgrade), 0 if equal/unknown, +1 if new > cur."""
    if not new_ver or not cur_ver:
        return 0
    width = max(len(new_ver), len(cur_ver))
    n_pad = new_ver + (0,) * (width - len(new_ver))
    c_pad = cur_ver + (0,) * (width - len(cur_ver))
    if n_pad < c_pad:
        return -1
    if n_pad > c_pad:
        return 1
    return 0


def _normalize_stem_family(filename: str) -> str:
    """Strip extension and trailing version/candidate tags so v4_31 and v4_32 share a family."""
    stem = Path(filename).stem
    stem = re.sub(
        r"_(?:MT4|MT5)_v\d+(?:[._]\d+)*(?:_[A-Za-z0-9_]+)?$",
        "",
        stem,
        flags=re.IGNORECASE,
    )
    stem = re.sub(
        r"_v\d+(?:[._]\d+)*(?:_[A-Za-z0-9_]+)?$",
        "",
        stem,
        flags=re.IGNORECASE,
    )
    return stem.lower()


def _load_tools_by_id(repo_root: Path) -> dict[str, dict[str, Any]]:
    tools = json.loads((repo_root / "tools.json").read_text(encoding="utf-8"))
    return {t["id"]: t for t in tools}


def _archive_path_for_product(repo_root: Path, tool_entry: dict[str, Any]) -> Path:
    url = str(tool_entry.get("fileUrl", ""))
    filename = url.rsplit("/", 1)[-1].replace("%20", " ")
    files_p = repo_root / "files" / filename
    if files_p.is_file():
        return files_p
    root_p = repo_root / filename
    if root_p.is_file():
        return root_p
    return files_p


def discover_incoming_batches(repo_root: Path) -> dict[str, list[Path]]:
    """Discover incoming files grouped by `<product_id>` or `_UNIDENTIFIED`."""
    inc_dir = repo_root / "incoming"
    if not inc_dir.is_dir():
        return {}

    tools_by_id = _load_tools_by_id(repo_root)
    batches: dict[str, list[Path]] = {}

    for child in sorted(inc_dir.iterdir()):
        if child.name == "_processed" or child.name.startswith("."):
            continue
        if child.is_dir():
            files = sorted(
                p for p in child.rglob("*")
                if p.is_file() and p.name.lower() not in _IGNORED_INCOMING_NAMES
            )
            if not files:
                continue
            key = child.name if child.name in tools_by_id else f"_UNKNOWN:{child.name}"
            batches.setdefault(key, []).extend(files)
        elif child.is_file() and child.name.lower() not in _IGNORED_INCOMING_NAMES:
            pid = identify_product_for_file(repo_root, child, tools_by_id)
            batches.setdefault(pid or "_UNIDENTIFIED", []).append(child)

    return batches


def identify_product_for_file(
    repo_root: Path,
    file_path: Path,
    tools_by_id: dict[str, dict[str, Any]] | None = None,
) -> str | None:
    """Resolve a flat incoming filename to a catalog `product_id`."""
    low = file_path.name.lower()
    for tokens, pid in _STEM_PRODUCT_HINTS:
        if any(tok in low for tok in tokens):
            return pid

    # Fallback: scan generated evidence JSONs for matching source/preset stems
    gen_dir = repo_root / "docs" / "generated"
    stem_low = Path(file_path.name).stem.lower()
    if gen_dir.is_dir():
        for ev_path in sorted(gen_dir.glob("*.evidence.json")):
            pid = ev_path.stem.replace(".evidence", "")
            spec = TOOL_SPECS.get(pid)
            if spec and spec.standalone_parent_id:
                continue
            ev = json.loads(ev_path.read_text(encoding="utf-8"))
            names = [s["filename"].lower() for s in ev.get("sources", [])] + [
                p["filename"].lower() for p in ev.get("presets", [])
            ]
            if any(stem_low in n or Path(n).stem.lower() == stem_low for n in names):
                return pid

    if tools_by_id:
        for pid in tools_by_id:
            if pid.replace("-", "_") in low:
                return pid
    return None


def _collect_baseline_headers(repo_root: Path, baseline_zip: Path) -> dict[str, bytes]:
    """Collect `.mqh` headers from product ZIP, repo `src/`, and installed MT terminals."""
    headers: dict[str, bytes] = {}

    for term_inc in (
        MT4_TERMINAL / "Indicators" / "1. Active LPH Indicators",
        MT5_TERMINAL_B / "Include",
        MT5_TERMINAL_A / "Include",
        MT5_TERMINAL_C / "Include",
    ):
        if term_inc.is_dir():
            for hp in term_inc.glob("*.mqh"):
                headers[hp.name] = hp.read_bytes()

    for src_sub in (repo_root / "src" / "mt4", repo_root / "src" / "mt5"):
        if src_sub.is_dir():
            for hp in src_sub.rglob("*.mqh"):
                headers[hp.name] = hp.read_bytes()

    if baseline_zip.is_file():
        with zipfile.ZipFile(baseline_zip, "r") as zf:
            for arc in zf.namelist():
                if arc.lower().endswith(".mqh"):
                    headers[Path(arc).name] = zf.read(arc)

    return headers


def _default_compiler_runner(
    source_path: Path,
    inc_root: Path,
    out_bin_dir: Path,
    platform: str,
) -> CompileOutcome:
    """Compile `.mq4` or `.mq5` inside a space-free sandbox via official MetaEditor CLI."""
    compiler = METAEDITOR5 if platform == "MT5" else METAEDITOR4
    if not compiler.is_file():
        return CompileOutcome(
            source_file=source_path.name,
            platform=platform,
            compiler_used=str(compiler),
            compiled_binary=None,
            errors=1,
            warnings=0,
            status="COMPILER_UNAVAILABLE",
            log_excerpt=f"MetaEditor binary not found at {compiler}. Run staging on the Windows runner.",
        )

    temp_base = Path(os.environ.get("LOCALAPPDATA") or tempfile.gettempdir()) / "Temp"
    if not temp_base.is_dir():
        temp_base = Path(tempfile.gettempdir())
    if " " in str(temp_base):
        temp_base = Path("C:/Windows/Temp")

    sub_root = "MQL5" if platform == "MT5" else "MQL4"
    bin_ext = ".ex5" if platform == "MT5" else ".ex4"

    with tempfile.TemporaryDirectory(prefix="lph_cmp_", dir=str(temp_base)) as td:
        sandbox = Path(td)
        mql_dir = sandbox / sub_root
        inc_dst = mql_dir / "Include"
        target_dir = mql_dir / "Indicators"
        inc_dst.mkdir(parents=True, exist_ok=True)
        target_dir.mkdir(parents=True, exist_ok=True)

        if inc_root.is_dir():
            for hdr in inc_root.glob("*.mqh"):
                shutil.copy2(hdr, inc_dst / hdr.name)
                shutil.copy2(hdr, target_dir / hdr.name)

        src_copy = target_dir / source_path.name
        shutil.copy2(source_path, src_copy)
        log_path = sandbox / f"{source_path.stem}.compile.log"

        subprocess.run(
            [str(compiler), f"/compile:{src_copy}", f"/inc:{mql_dir}", f"/log:{log_path}"],
            capture_output=True,
            timeout=120,
        )

        log_text = ""
        if log_path.is_file():
            for enc in ("utf-16", "utf-8", "latin-1"):
                try:
                    log_text = log_path.read_text(encoding=enc)
                    break
                except UnicodeDecodeError:
                    continue

        result_lines = [ln.strip() for ln in log_text.splitlines() if "Result:" in ln]
        errors = 1
        warnings = 0
        if result_lines:
            m = re.search(r"Result:\s*(\d+)\s+errors?,\s*(\d+)\s+warnings?", result_lines[-1], re.I)
            if m:
                errors = int(m.group(1))
                warnings = int(m.group(2))

        expected_bin = target_dir / f"{source_path.stem}{bin_ext}"
        copied_bin: str | None = None
        if errors == 0 and expected_bin.is_file():
            out_bin_dir.mkdir(parents=True, exist_ok=True)
            dst_bin = out_bin_dir / expected_bin.name
            shutil.copy2(expected_bin, dst_bin)
            copied_bin = expected_bin.name

        excerpt_lines = [ln.strip() for ln in log_text.splitlines() if ": error" in ln.lower() or "Result:" in ln]
        return CompileOutcome(
            source_file=source_path.name,
            platform=platform,
            compiler_used=compiler.name,
            compiled_binary=copied_bin,
            errors=errors,
            warnings=warnings,
            status="PASSED" if (errors == 0 and copied_bin) else "FAILED",
            log_excerpt="\n".join(excerpt_lines[:8]),
        )


def _detect_zip_root_prefix(baseline_zip: Path, fallback_root: str) -> str:
    if not baseline_zip.is_file():
        return fallback_root
    with zipfile.ZipFile(baseline_zip, "r") as zf:
        tops = {name.split("/", 1)[0] for name in zf.namelist() if "/" in name}
    if len(tops) == 1:
        return next(iter(tops))
    return fallback_root


def _resolve_arcname_in_zip(
    existing_names: list[str],
    zip_root: str,
    file_path: Path,
    is_ea: bool,
) -> tuple[str, list[str]]:
    """Determine archive destination path and any superseded entries from the same stem family."""
    fname = file_path.name
    low = fname.lower()

    # Exact filename match keeps identical path
    for arc in existing_names:
        if Path(arc).name.lower() == low:
            return arc, [arc]

    # Check if an older version of the same stem family lives inside the ZIP
    fam = _normalize_stem_family(fname)
    ext_low = file_path.suffix.lower()
    superseded = [
        arc for arc in existing_names
        if Path(arc).suffix.lower() == ext_low and _normalize_stem_family(Path(arc).name) == fam
    ]
    if ext_low in (".mq5", ".ex5") and superseded:
        parent = str(Path(superseded[0]).parent).replace("\\", "/")
        return f"{parent}/{fname}", superseded
    if ext_low in (".mq4", ".ex4") and superseded:
        parent = str(Path(superseded[0]).parent).replace("\\", "/")
        return f"{parent}/{fname}", superseded

    # Otherwise map cleanly by extension + platform folder layout
    has_split_dirs = any("/MT5/" in n or "/MT4/" in n for n in existing_names)
    if ext_low in (".mq5", ".ex5"):
        sub = "Experts" if is_ea else "Indicators"
        prefix = f"{zip_root}/MT5/{sub}" if has_split_dirs else zip_root
        return f"{prefix}/{fname}", []
    if ext_low in (".mq4", ".ex4"):
        sub = "Experts" if is_ea else "Indicators"
        prefix = f"{zip_root}/MT4/{sub}" if has_split_dirs else zip_root
        return f"{prefix}/{fname}", []
    if ext_low == ".mqh":
        if any("/Include/" in n for n in existing_names):
            inc_dir = str(Path(next(n for n in existing_names if "/Include/" in n)).parent).replace("\\", "/")
            return f"{inc_dir}/{fname}", []
        return f"{zip_root}/Include/{fname}", []
    if ext_low == ".set":
        if any("/Presets/" in n for n in existing_names):
            return f"{zip_root}/Presets/{fname}", []
        return f"{zip_root}/{fname}", []
    if ext_low in (".md", ".pdf", ".txt"):
        return f"{zip_root}/Docs/{fname}", []
    return f"{zip_root}/{fname}", []


_INPUT_DECL_RE = re.compile(
    r"^\s*(?:input|extern|sinput)\s+[A-Za-z_]\w*\s+([A-Za-z_]\w*)\s*(?:=|;)",
    re.MULTILINE,
)


def extract_all_declared_input_names(raw: bytes) -> set[str]:
    """Return every declared input/extern/sinput name (including section divider strings)."""
    text = strip_comments(raw.decode("utf-8", errors="replace"))
    return {m.group(1).lower() for m in _INPUT_DECL_RE.finditer(text)}


def _validate_presets(
    incoming_presets: list[Path],
    baseline_zip: Path,
    incoming_sources: list[SourceEvidence],
    incoming_source_bytes: dict[str, bytes] | None = None,
) -> list[dict[str, Any]]:
    """Validate incoming `.set` presets (and matching baseline presets) against declared source inputs."""
    known_inputs: dict[str, set[str]] = {}
    all_input_names: set[str] = set()
    for src in incoming_sources:
        s_inputs = {inp.name.lower() for inp in src.inputs}
        if incoming_source_bytes and src.filename in incoming_source_bytes:
            s_inputs.update(extract_all_declared_input_names(incoming_source_bytes[src.filename]))
        known_inputs[src.filename.lower()] = s_inputs
        all_input_names.update(s_inputs)

    # Also gather existing inputs from sibling `.mq4`/`.mq5` in baseline ZIP so multi-tool packs validate cleanly
    if baseline_zip.is_file():
        with zipfile.ZipFile(baseline_zip, "r") as zf:
            for arc in zf.namelist():
                if arc.lower().endswith((".mq4", ".mq5")):
                    base = Path(arc).name.lower()
                    if base not in known_inputs:
                        raw_src = zf.read(arc)
                        ev = parse_mql_source(Path(arc).name, raw_src)
                        s_inputs = {inp.name.lower() for inp in ev.inputs}
                        s_inputs.update(extract_all_declared_input_names(raw_src))
                        known_inputs[base] = s_inputs
                        all_input_names.update(s_inputs)

    checks: list[dict[str, Any]] = []
    seen_presets: dict[str, bytes] = {}
    for p in incoming_presets:
        seen_presets[p.name] = p.read_bytes()

    if not seen_presets and baseline_zip.is_file() and incoming_sources:
        with zipfile.ZipFile(baseline_zip, "r") as zf:
            for arc in sorted(zf.namelist()):
                if arc.lower().endswith(".set"):
                    seen_presets[Path(arc).name] = zf.read(arc)

    for pname, raw in sorted(seen_presets.items()):
        parsed = parse_set_file(pname, raw)
        keys = [k for k in parsed.get("values", {}) if k.isidentifier()]
        missing = [k for k in keys if k.lower() not in all_input_names]
        checks.append({
            "preset": pname,
            "source": "incoming" if any(p.name == pname for p in incoming_presets) else "baseline",
            "total_keys": len(keys),
            "unmatched_keys": missing,
            "status": "PASSED" if not missing else "MISMATCH",
        })
    return checks


def _render_release_report(manifest: dict[str, Any]) -> str:
    """Render concise, human-actionable Markdown release report for a staged/promoted build."""
    lines = [
        f"# Release Report — `{manifest['product_id']}`",
        "",
        f"- **Generated (UTC):** `{manifest['generated_utc']}`",
        f"- **Status:** `{manifest['status']}`",
        f"- **Detected Version Transition:** `{manifest['current_version']}` -> `{manifest['proposed_version']}`",
        f"- **Candidate Build Tag:** `{'YES (' + ', '.join(manifest['candidate_flags']) + ')' if manifest['candidate_flags'] else 'NO'}`",
        f"- **Version Downgrade Check:** `{manifest['downgrade_status']}`",
        "",
        "## Checks Summary",
        "",
        "| Gate | Result | Details |",
        "| :--- | :--- | :--- |",
        f"| Product Identification | `PASSED` | Mapped `{len(manifest['incoming_files'])}` file(s) -> `{manifest['archive_filename']}` |",
        f"| Dependencies (`#include`) | `{manifest['dependency_gate']}` | {manifest['dependency_summary']} |",
        f"| Compilation (MetaEditor) | `{manifest['compile_gate']}` | {manifest['compile_summary']} |",
        f"| Preset (`.set`) Validation | `{manifest['preset_gate']}` | {manifest['preset_summary']} |",
        f"| Safety / Execution Check | `INFO` | `places_orders={manifest['places_orders_detected']}`, `uses_webrequest={manifest['uses_webrequest_detected']}` |",
        f"| Runtime Chart Verification | `{manifest['runtime_gate']}` | {manifest.get('runtime_note') or 'Awaiting chart load test in MetaTrader'} |",
        "",
    ]

    if manifest["blockers"]:
        lines.extend(["## Failures / Hard Blockers", ""])
        for b in manifest["blockers"]:
            lines.append(f"- **BLOCKER:** {b}")
        lines.append("")

    if manifest["warnings"]:
        lines.extend(["## Warnings & Exceptions", ""])
        for w in manifest["warnings"]:
            lines.append(f"- {w}")
        lines.append("")

    lines.extend(["## Compilation Details", ""])
    if manifest["compile_results"]:
        for cr in manifest["compile_results"]:
            lines.append(
                f"- `{cr['source_file']}` ({cr['platform']}, `{cr['compiler_used']}`): "
                f"**{cr['status']}** — {cr['errors']} errors, {cr['warnings']} warnings"
                + (f" -> `{cr['compiled_binary']}`" if cr.get("compiled_binary") else "")
            )
            if cr.get("log_excerpt") and cr["status"] != "PASSED":
                lines.append("  ```text\n  " + cr["log_excerpt"].replace("\n", "\n  ") + "\n  ```")
    else:
        lines.append("- No `.mq4`/`.mq5` source files changed in this drop (non-code asset/preset update).")
    lines.append("")

    if manifest.get("downstream_bundles"):
        lines.extend(["## Downstream Grouped Bundles Referencing Same Stems", ""])
        for b in manifest["downstream_bundles"]:
            lines.append(f"- `{b}` (not automatically modified during solo staging)")
        lines.append("")

    lines.extend(["## Staged Outputs & Required Manual Actions", ""])
    lines.append(f"- Staged Download ZIP: `{manifest['staged_zip_rel']}` (`{manifest['staged_file_size']}`)")
    lines.append(f"- Staged Documentation: `{manifest['staged_doc_rel']}`")
    lines.append(f"- Staged NotebookLM Package: `{manifest['staged_notebooklm_rel']}`")
    lines.append("")

    if manifest["status"] == "APPROVED_PROMOTED_LOCALLY":
        lines.extend([
            "### Promoted Production State (Awaiting Your Git Push)",
            "",
            f"- Approved by: `{manifest['approved_by']}` at `{manifest['approved_utc']}`",
            f"- Runtime Verification Note: `{manifest['runtime_note']}`",
            f"- Backup Snapshot Created: `{manifest['backup_dir_rel']}`",
            "",
            "Run when ready to deploy to GitHub (`main` + Pages/GoDaddy raw URLs):",
            "```powershell",
            f"git add files/ tools.json docs/ notebooklm_packages/ staging/ && git commit -m \"Release {manifest['product_id']} {manifest['proposed_version']}\" && git push origin main",
            "```",
        ])
    else:
        lines.extend([
            "### Next Manual Actions Before Production",
            "",
            f"1. Attach compiled binary from `{manifest['staged_artifacts_rel']}` onto a non-trading chart in MetaTrader and confirm zero init/runtime errors.",
            "2. Once chart behavior is verified, run the explicit approval gate command:",
            "```powershell",
            (
                f"python -m pipeline.release_workflow approve --product {manifest['product_id']} "
                f"--approved-by \"<your-name>\" "
                f"--runtime-verified \"<MT4/MT5 build, chart symbol/TF tested, 0 Journal errors>\""
            ),
            "```",
        ])
    lines.append("")
    return "\n".join(lines)


def stage_incoming_releases(
    repo_root: Path,
    *,
    product_filter: str | None = None,
    compiler_runner: CompilerRunner = _default_compiler_runner,
) -> list[dict[str, Any]]:
    """Inspect `incoming/`, verify gates, compile in sandbox, and stage package/docs/NotebookLM."""
    batches = discover_incoming_batches(repo_root)
    if product_filter:
        batches = {k: v for k, v in batches.items() if k == product_filter}

    staging_root = repo_root / "staging"
    staging_root.mkdir(parents=True, exist_ok=True)
    tools_by_id = _load_tools_by_id(repo_root)
    reports: list[dict[str, Any]] = []

    for key, files in sorted(batches.items()):
        if key.startswith("_"):
            bad_dir = staging_root / "_unidentified"
            bad_dir.mkdir(parents=True, exist_ok=True)
            msg = (
                "# Unidentified Incoming Drop\n\n"
                f"Could not map these files to a known catalog product (`{key}`):\n"
                + "\n".join(f"- `{p.relative_to(repo_root)}`" for p in files)
                + "\n\nMove files into `incoming/<product_id>/` and re-run `stage`.\n"
            )
            (bad_dir / "RELEASE_REPORT.md").write_text(msg, encoding="utf-8")
            (staging_root / "LATEST_RELEASE_REPORT.md").write_text(msg, encoding="utf-8")
            reports.append({"product_id": key, "status": "BLOCKED_UNIDENTIFIED", "files": [str(p) for p in files]})
            continue

        manifest = _stage_single_product(
            repo_root=repo_root,
            product_id=key,
            incoming_files=files,
            tool_entry=tools_by_id[key],
            tools_by_id=tools_by_id,
            compiler_runner=compiler_runner,
        )
        reports.append(manifest)

    return reports


def _stage_single_product(
    repo_root: Path,
    product_id: str,
    incoming_files: list[Path],
    tool_entry: dict[str, Any],
    tools_by_id: dict[str, dict[str, Any]],
    compiler_runner: CompilerRunner,
) -> dict[str, Any]:
    stage_dir = repo_root / "staging" / product_id
    if stage_dir.exists():
        shutil.rmtree(stage_dir)
    stage_dir.mkdir(parents=True, exist_ok=True)
    artifacts_dir = stage_dir / "artifacts"
    artifacts_dir.mkdir(parents=True, exist_ok=True)

    baseline_zip = _archive_path_for_product(repo_root, tool_entry)
    baseline_headers = _collect_baseline_headers(repo_root, baseline_zip)
    for fp in incoming_files:
        if fp.suffix.lower() == ".mqh":
            baseline_headers[fp.name] = fp.read_bytes()

    # Stage headers folder for isolated compilation
    compile_inc_dir = stage_dir / "_sandbox_include"
    compile_inc_dir.mkdir(parents=True, exist_ok=True)
    for hname, hbytes in baseline_headers.items():
        (compile_inc_dir / hname).write_bytes(hbytes)

    # 1. Inspect sources, versions, dependencies, and compile `.mq4`/`.mq5`
    incoming_sources: list[SourceEvidence] = []
    compile_results: list[CompileOutcome] = []
    missing_deps: list[str] = []
    dep_notes: list[str] = []
    candidate_flags: list[str] = []
    compiled_binaries: list[Path] = []
    incoming_presets: list[Path] = []

    for fp in incoming_files:
        shutil.copy2(fp, artifacts_dir / fp.name)
        ext = fp.suffix.lower()
        for tok in _CANDIDATE_TOKENS:
            if tok in fp.name.lower() and tok not in candidate_flags:
                candidate_flags.append(tok)

        if ext in (".mq4", ".mq5"):
            raw = fp.read_bytes()
            ev = parse_mql_source(fp.name, raw)
            incoming_sources.append(ev)

            for inc in ev.includes:
                inc_name = Path(inc).name
                if inc_name in baseline_headers:
                    src_tag = "incoming" if any(f.name == inc_name for f in incoming_files) else "baseline/include"
                    dep_notes.append(f"`{fp.name}` -> `{inc_name}` ({src_tag})")
                else:
                    missing_deps.append(f"`{fp.name}` requires missing `{inc_name}`")

            plat = "MT5" if ext == ".mq5" else "MT4"
            res = compiler_runner(fp, compile_inc_dir, artifacts_dir, plat)
            compile_results.append(res)
            if res.compiled_binary:
                compiled_binaries.append(artifacts_dir / res.compiled_binary)
        elif ext == ".set":
            incoming_presets.append(fp)

    # 2. Version reconciliation & downgrade check (compare against baseline same-family source + tools.json)
    cur_suite_ver_str = str(tool_entry.get("version", ""))
    cur_suite_ver_tuple = _parse_version_tuple(cur_suite_ver_str)

    baseline_sources_by_family: dict[str, tuple[str, tuple[int, ...] | None]] = {}
    if baseline_zip.is_file():
        with zipfile.ZipFile(baseline_zip, "r") as zf:
            for arc in zf.namelist():
                if arc.lower().endswith((".mq4", ".mq5")):
                    b_ev = parse_mql_source(Path(arc).name, zf.read(arc))
                    b_fn_t = _parse_version_tuple(b_ev.filename)
                    b_prop_t = _parse_version_tuple(b_ev.version)
                    b_ver_t = b_fn_t if (b_fn_t and (not b_prop_t or b_fn_t >= b_prop_t)) else b_prop_t
                    b_ver_s = (
                        f"v{'.'.join(map(str, b_ver_t))}"
                        if b_ver_t
                        else (b_ev.version or cur_suite_ver_str)
                    )
                    fam = f"{b_ev.platform}:{_normalize_stem_family(b_ev.filename)}"
                    baseline_sources_by_family[fam] = (b_ver_s, b_ver_t)

    is_downgrade = False
    downgrade_details: list[str] = []
    detected_ver_candidates: list[tuple[str, tuple[int, ...] | None]] = []
    for src in incoming_sources:
        fn_t = _parse_version_tuple(src.filename)
        prop_t = _parse_version_tuple(src.version)
        if fn_t and (not prop_t or fn_t > prop_t):
            src_ver_s, src_ver_t = f"v{'.'.join(map(str, fn_t))}", fn_t
        elif src.version:
            src_ver_s = src.version if src.version.lower().startswith("v") else f"v{src.version}"
            src_ver_t = prop_t
        else:
            src_ver_s, src_ver_t = cur_suite_ver_str, cur_suite_ver_tuple

        detected_ver_candidates.append((src_ver_s, src_ver_t))
        fam_key = f"{src.platform}:{_normalize_stem_family(src.filename)}"
        base_ver_s, base_ver_t = baseline_sources_by_family.get(
            fam_key, (cur_suite_ver_str, cur_suite_ver_tuple)
        )
        if _compare_versions(src_ver_t, base_ver_t) < 0:
            is_downgrade = True
            downgrade_details.append(f"`{src.filename}` (`{src_ver_s}` < baseline `{base_ver_s}`)")

    if detected_ver_candidates:
        detected_ver_candidates.sort(key=lambda item: item[1] or (0,), reverse=True)
        top_in_str, top_in_tuple = detected_ver_candidates[0]
        # Never silently lower a multi-module suite's tools.json headline version for a unchanged submodule
        if not is_downgrade and _compare_versions(top_in_tuple, cur_suite_ver_tuple) < 0:
            proposed_ver_str, proposed_ver_tuple = cur_suite_ver_str, cur_suite_ver_tuple
        else:
            proposed_ver_str, proposed_ver_tuple = top_in_str, top_in_tuple
    else:
        proposed_ver_str, proposed_ver_tuple = cur_suite_ver_str, cur_suite_ver_tuple

    cmp_ver = -1 if is_downgrade else _compare_versions(proposed_ver_tuple, cur_suite_ver_tuple)
    cur_ver_str = cur_suite_ver_str
    downgrade_status = "DOWNGRADE_DETECTED" if is_downgrade else ("UPGRADE" if cmp_ver > 0 else "SAME_OR_PATCH")

    # 3. Preset validation
    preset_checks = _validate_presets(incoming_presets, baseline_zip, incoming_sources)
    preset_mismatches = [c for c in preset_checks if c["status"] != "PASSED"]

    # 4. Downstream grouped bundle detection
    incoming_families = {_normalize_stem_family(p.name) for p in incoming_files if p.suffix.lower() in _MT_INDICATOR_EXTS}
    downstream_bundles: list[str] = []
    for bid, b_entry in tools_by_id.items():
        if bid == product_id:
            continue
        bz = _archive_path_for_product(repo_root, b_entry)
        if bz.is_file():
            with zipfile.ZipFile(bz, "r") as zf:
                if any(_normalize_stem_family(Path(n).name) in incoming_families for n in zf.namelist()):
                    downstream_bundles.append(bid)

    # 5. Evaluate blockers & warnings
    blockers: list[str] = []
    warnings: list[str] = []
    if missing_deps:
        blockers.extend(missing_deps)
    failed_compiles = [c for c in compile_results if c.status != "PASSED"]
    if failed_compiles:
        blockers.extend(f"Compile `{c.source_file}` failed ({c.status}, {c.errors} error(s))." for c in failed_compiles)
    if preset_mismatches:
        blockers.extend(
            f"Preset `{c['preset']}` has {len(c['unmatched_keys'])} unmatched key(s): {', '.join(c['unmatched_keys'][:5])}"
            for c in preset_mismatches
        )
    if is_downgrade:
        warnings.append(
            "Version downgrade detected (" + "; ".join(downgrade_details) + "). Explicit `--allow-downgrade` required."
        )
    if candidate_flags:
        warnings.append(
            f"Candidate build markers detected ({', '.join(candidate_flags)}). Requires live chart runtime verification before `approve`."
        )

    # 6. Build isolated staged ZIP (never modifying `files/`)
    zip_name = baseline_zip.name
    staged_zip_path = stage_dir / zip_name
    existing_entries: dict[str, bytes] = {}
    if baseline_zip.is_file():
        with zipfile.ZipFile(baseline_zip, "r") as zf:
            for n in zf.namelist():
                if not n.endswith("/"):
                    existing_entries[n] = zf.read(n)

    fallback_root = zip_name.replace(".zip", "")
    zip_root = _detect_zip_root_prefix(baseline_zip, fallback_root)
    files_to_overlay = [artifacts_dir / fp.name for fp in incoming_files] + compiled_binaries
    # De-duplicate keeping latest path
    overlay_unique = {p.name: p for p in files_to_overlay}
    places_orders_any = any(s.places_orders for s in incoming_sources)
    uses_webrequest_any = any(bool(s.web_urls) for s in incoming_sources)

    for ov_path in overlay_unique.values():
        existing_names = list(existing_entries.keys())
        is_ea = any(s.filename == ov_path.name and s.classification == "expert" for s in incoming_sources) or "_ea" in ov_path.stem.lower()
        target_arc, superseded = _resolve_arcname_in_zip(existing_names, zip_root, ov_path, is_ea)
        for old_arc in superseded:
            existing_entries.pop(old_arc, None)
        existing_entries[target_arc] = ov_path.read_bytes()

    with zipfile.ZipFile(staged_zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zout:
        for arc in sorted(existing_entries):
            zout.writestr(arc, existing_entries[arc])

    # 7. Generate staged docs + staged NotebookLM package for ONLY this product
    staged_entry = dict(tool_entry)
    staged_entry["version"] = proposed_ver_str
    staged_entry["fileSize"] = _format_size(staged_zip_path.stat().st_size)
    staged_entry["updated"] = date.today().isoformat()

    staged_docs_ev_dir = stage_dir / "docs" / "generated"
    staged_docs_md_dir = stage_dir / "docs" / "tools"
    staged_nlm_dir = stage_dir / "notebooklm"

    if product_id in TOOL_SPECS:
        ev = generate_single_tool_documentation(
            repo_root=repo_root,
            tool_id=product_id,
            tool_entry=staged_entry,
            archive_path=staged_zip_path,
            out_evidence_dir=staged_docs_ev_dir,
            out_docs_dir=staged_docs_md_dir,
            update_index=False,
        )
        generate_single_notebooklm_package(
            repo_root=repo_root,
            tool_id=product_id,
            evidence=ev,
            out_pkg_dir=staged_nlm_dir,
            update_index=False,
        )

    shutil.rmtree(compile_inc_dir, ignore_errors=True)

    status = "BLOCKED_FIX_REQUIRED" if blockers else "STAGED_AWAITING_APPROVAL"
    manifest: dict[str, Any] = {
        "product_id": product_id,
        "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "status": status,
        "incoming_files": [str(p.relative_to(repo_root)).replace("\\", "/") for p in incoming_files],
        "artifact_files": [p.name for p in overlay_unique.values()],
        "archive_filename": zip_name,
        "current_version": cur_ver_str,
        "proposed_version": proposed_ver_str,
        "is_downgrade": is_downgrade,
        "downgrade_status": downgrade_status,
        "candidate_flags": candidate_flags,
        "dependency_gate": "FAILED" if missing_deps else "PASSED",
        "dependency_summary": (
            f"{len(missing_deps)} missing header(s)" if missing_deps else f"All {len(dep_notes)} #include(s) resolved"
        ),
        "dependencies": dep_notes,
        "compile_gate": (
            "FAILED" if failed_compiles else ("PASSED" if compile_results else "SKIPPED_NON_CODE")
        ),
        "compile_summary": (
            f"{len(compile_results) - len(failed_compiles)}/{len(compile_results)} compiled with 0 errors"
            if compile_results
            else "No .mq4/.mq5 files in drop"
        ),
        "compile_results": [c.__dict__ for c in compile_results],
        "preset_gate": (
            "FAILED" if preset_mismatches else ("PASSED" if preset_checks else "NO_PRESETS_FOUND")
        ),
        "preset_summary": (
            f"{len(preset_checks) - len(preset_mismatches)}/{len(preset_checks)} .set file(s) 100% matched"
            if preset_checks
            else "No .set files applicable"
        ),
        "preset_checks": preset_checks,
        "places_orders_detected": places_orders_any,
        "uses_webrequest_detected": uses_webrequest_any,
        "runtime_gate": "PENDING_RUNTIME_VERIFICATION",
        "runtime_note": "",
        "downstream_bundles": downstream_bundles,
        "blockers": blockers,
        "warnings": warnings,
        "staged_zip_rel": f"staging/{product_id}/{zip_name}",
        "staged_zip_sha256": _sha256_file(staged_zip_path),
        "staged_file_size": staged_entry["fileSize"],
        "staged_artifacts_rel": f"staging/{product_id}/artifacts/",
        "staged_doc_rel": f"staging/{product_id}/docs/tools/{product_id}.md",
        "staged_notebooklm_rel": f"staging/{product_id}/notebooklm/{product_id}_notebooklm_package.zip",
        "staged_tool_entry": staged_entry,
    }

    report_md = _render_release_report(manifest)
    (stage_dir / "release_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    (stage_dir / "RELEASE_REPORT.md").write_text(report_md, encoding="utf-8")
    (repo_root / "staging" / "LATEST_RELEASE_REPORT.md").write_text(report_md, encoding="utf-8")
    return manifest


def approve_staged_release(
    repo_root: Path,
    product_id: str,
    *,
    approved_by: str,
    runtime_verified: str,
    allow_downgrade: bool = False,
    allow_preset_mismatch: bool = False,
) -> dict[str, Any]:
    """Verify every release gate and promote staged release for ONE product into production locally."""
    stage_dir = repo_root / "staging" / product_id
    manifest_path = stage_dir / "release_manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"No staged manifest found at {manifest_path}. Run `stage` first.")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    # Strict release gate enforcement
    errors: list[str] = []
    if manifest["dependency_gate"] != "PASSED":
        errors.append("Dependency check failed: " + manifest["dependency_summary"])
    if manifest["compile_gate"] == "FAILED":
        errors.append("MetaEditor compilation gate failed: " + manifest["compile_summary"])
    if manifest["preset_gate"] == "FAILED" and not allow_preset_mismatch:
        errors.append("Preset compatibility gate failed (pass --allow-preset-mismatch to override intentionally).")
    if manifest.get("is_downgrade") and not allow_downgrade:
        errors.append("Version downgrade blocked (pass --allow-downgrade to override intentionally).")
    if not runtime_verified.strip():
        errors.append("Runtime verification attestation is required via --runtime-verified \"...\".")
    if not approved_by.strip():
        errors.append("Approver identity is required via --approved-by \"...\".")

    staged_zip = repo_root / manifest["staged_zip_rel"]
    if not staged_zip.is_file():
        errors.append(f"Missing staged ZIP {staged_zip}")

    if errors:
        raise ValueError("Approval gate refused promotion:\n- " + "\n- ".join(errors))

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    backup_dir = repo_root / "backups" / f"{ts}_{product_id}"
    backup_dir.mkdir(parents=True, exist_ok=True)

    # 1. Backup existing working production artifacts before overwriting
    prod_zip = repo_root / "files" / manifest["archive_filename"]
    if prod_zip.is_file():
        shutil.copy2(prod_zip, backup_dir / prod_zip.name)
    tools_path = repo_root / "tools.json"
    shutil.copy2(tools_path, backup_dir / "tools.json")
    for rel in (f"docs/generated/{product_id}.evidence.json", f"docs/tools/{product_id}.md"):
        rp = repo_root / rel
        if rp.is_file():
            dst = backup_dir / rp.name
            shutil.copy2(rp, dst)

    # 2. Promote staged ZIP -> `files/` (+ optional root mirror)
    prod_zip.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(staged_zip, prod_zip)
    mirror_name = _ROOT_MIRRORS.get(prod_zip.name)
    if mirror_name:
        shutil.copy2(staged_zip, repo_root / mirror_name)

    # 3. Sync verified `.mq4`/`.ex4` or `.mq5`/`.ex5` into canonical `src/`
    artifacts_dir = stage_dir / "artifacts"
    if artifacts_dir.is_dir():
        for ap in artifacts_dir.iterdir():
            if not ap.is_file():
                continue
            ext = ap.suffix.lower()
            if ext in (".mq5", ".ex5"):
                dst_dir = repo_root / "src" / "mt5"
                dst_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ap, dst_dir / ap.name)
            elif ext in (".mq4", ".ex4"):
                dst_dir = repo_root / "src" / "mt4"
                dst_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ap, dst_dir / ap.name)

    # 4. Update ONLY this tool inside `tools.json`
    tools_list = json.loads(tools_path.read_text(encoding="utf-8"))
    updated_entry = manifest["staged_tool_entry"]
    updated_entry["fileSize"] = _format_size(prod_zip.stat().st_size)
    updated_entry["updated"] = date.today().isoformat()
    for idx, item in enumerate(tools_list):
        if item.get("id") == product_id:
            merged = dict(item)
            merged.update({
                "version": updated_entry["version"],
                "fileSize": updated_entry["fileSize"],
                "updated": updated_entry["updated"],
            })
            tools_list[idx] = merged
            break
    tools_path.write_text(json.dumps(tools_list, indent=2) + "\n", encoding="utf-8")

    # 5. Regenerate ONLY this tool's production documentation + NotebookLM package
    if product_id in TOOL_SPECS:
        ev = generate_single_tool_documentation(
            repo_root=repo_root,
            tool_id=product_id,
            update_index=True,
        )
        generate_single_notebooklm_package(
            repo_root=repo_root,
            tool_id=product_id,
            evidence=ev,
            update_index=True,
        )

    # 6. Archive processed files out of `incoming/`
    processed_dir = repo_root / "incoming" / "_processed" / f"{ts}_{product_id}"
    processed_dir.mkdir(parents=True, exist_ok=True)
    for rel_in in manifest["incoming_files"]:
        src_in = repo_root / rel_in
        if src_in.is_file():
            shutil.move(str(src_in), str(processed_dir / src_in.name))

    # Clean empty `incoming/<product_id>` dir if used
    inc_sub = repo_root / "incoming" / product_id
    if inc_sub.is_dir() and not any(inc_sub.iterdir()):
        inc_sub.rmdir()

    # 7. Finalize manifest + release report (local only; never git pushes automatically)
    manifest["status"] = "APPROVED_PROMOTED_LOCALLY"
    manifest["runtime_gate"] = "VERIFIED"
    manifest["runtime_note"] = runtime_verified.strip()
    manifest["approved_by"] = approved_by.strip()
    manifest["approved_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    manifest["backup_dir_rel"] = str(backup_dir.relative_to(repo_root)).replace("\\", "/")

    report_md = _render_release_report(manifest)
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    (stage_dir / "RELEASE_REPORT.md").write_text(report_md, encoding="utf-8")
    (repo_root / "staging" / "LATEST_RELEASE_REPORT.md").write_text(report_md, encoding="utf-8")
    return manifest


def _build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Limitless PH Tools incoming/ release workflow")
    sub = parser.add_subparsers(dest="command", required=True)

    st = sub.add_parser("stage", help="Inspect incoming/ & video_incoming/ drops, verify gates, and stage outputs.")
    st.add_argument("--product", help="Optional product ID filter to stage.")
    st.add_argument(
        "--only",
        choices=("all", "code", "video"),
        default="all",
        help="Limit staging to code drops, video drops, or both (default: all).",
    )
    st.add_argument("--skip-remote-check", action="store_true", help="Skip Firebase Storage dedup lookup during video stage.")

    ap = sub.add_parser("approve", help="Enforce gates and promote one staged product (code and/or video) locally.")
    ap.add_argument("--product", required=True, help="Target product ID in staging/<product_id>/")
    ap.add_argument("--approved-by", required=True, help="Approver name/handle recorded in release report.")
    ap.add_argument("--runtime-verified", required=True, help="MetaTrader chart / tutorial playback test evidence note.")
    ap.add_argument("--allow-downgrade", action="store_true", help="Allow lower version number than current.")
    ap.add_argument("--allow-preset-mismatch", action="store_true", help="Allow unmatched preset keys intentionally.")
    ap.add_argument("--dry-run-video", action="store_true", help="Simulate video approval without Firebase Storage upload.")
    ap.add_argument("--deploy-git", action="store_true", help="Explicitly commit & push approved changes to origin/main.")
    return parser


def main(argv: list[str] | None = None) -> int:
    from .video_workflow import approve_video_release, stage_video_releases

    repo_root = Path(__file__).resolve().parent.parent
    args = _build_arg_parser().parse_args(argv)

    if args.command == "stage":
        has_blockers = False
        ran_any = False
        if args.only in ("all", "code"):
            reports = stage_incoming_releases(repo_root, product_filter=args.product)
            if reports:
                ran_any = True
                for r in reports:
                    status = r.get("status", "UNKNOWN")
                    print(f"[stage] {r.get('product_id')}: {status}")
                    if "BLOCKED" in status:
                        has_blockers = True
                        for b in r.get("blockers", []):
                            print(f"  - BLOCKER: {b}")
        if args.only in ("all", "video"):
            vout = stage_video_releases(
                repo_root,
                product_filter=args.product,
                check_remote_dedup=not args.skip_remote_check,
            )
            for note in vout["missing_notes"]:
                print(f"[video-stage] NOTICE: {note}")
            for m in vout["manifests"]:
                ran_any = True
                print(f"[video-stage] {m['product_id']}: {m['status']}")
                if m.get("blockers"):
                    has_blockers = True
                    for b in m["blockers"]:
                        print(f"  - BLOCKER: {b}")
        if not ran_any:
            print("[stage] No pending files found in incoming/ or video_incoming/.")
        return 1 if has_blockers else 0

    if args.command == "approve":
        code_manifest_p = repo_root / "staging" / args.product / "release_manifest.json"
        video_manifest_p = repo_root / "staging" / args.product / "video" / "video_manifest.json"
        has_pending_code = False
        if code_manifest_p.is_file():
            cm = json.loads(code_manifest_p.read_text(encoding="utf-8"))
            has_pending_code = cm.get("status") != "APPROVED_PROMOTED_LOCALLY"
        has_pending_video = False
        if video_manifest_p.is_file():
            vm = json.loads(video_manifest_p.read_text(encoding="utf-8"))
            has_pending_video = vm.get("status") not in ("APPROVED_VIDEO_PUBLISHED", "APPROVED_DRY_RUN")

        if not has_pending_code and not has_pending_video:
            print(f"[approve] REFUSED: No pending staged code or video release for `{args.product}`.", file=sys.stderr)
            return 1

        if has_pending_code:
            try:
                res = approve_staged_release(
                    repo_root,
                    args.product,
                    approved_by=args.approved_by,
                    runtime_verified=args.runtime_verified,
                    allow_downgrade=args.allow_downgrade,
                    allow_preset_mismatch=args.allow_preset_mismatch,
                )
            except (FileNotFoundError, ValueError) as exc:
                print(f"[approve] REFUSED: {exc}", file=sys.stderr)
                return 1
            print(
                f"[approve] Promoted code {res['product_id']} ({res['proposed_version']}) locally.\n"
                f"  Backup: {res['backup_dir_rel']}\n"
                f"  Report: staging/{res['product_id']}/RELEASE_REPORT.md"
            )

        if has_pending_video:
            try:
                vres = approve_video_release(
                    repo_root,
                    args.product,
                    approved_by=args.approved_by,
                    note=args.runtime_verified,
                    dry_run=args.dry_run_video,
                    deploy_git=args.deploy_git and not has_pending_code,
                )
            except Exception as exc:
                print(f"[video-approve] REFUSED: {exc}", file=sys.stderr)
                return 1
            print(
                f"[video-approve] {vres['product_id']}: {vres['status']}\n"
                f"  Backup: {vres['backup_dir_rel']}\n"
                f"  Archived MP4: {vres['archived_video_rel']}\n"
                f"  Report: staging/{vres['product_id']}/video/VIDEO_RELEASE_REPORT.md"
            )
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
