"""Official Google Cloud Gemini Notebook Enterprise REST API (`v1alpha`) client & preflight checker.

Implements ONLY official documented endpoints on `discoveryengine.googleapis.com/v1alpha`:
- `notebooks.create`
- `notebooks.sources:batchCreate`
- `notebooks.sources:uploadFile` (raw protocol for `.md`, `.pdf`, `.png`, `.jpg`, `.txt`)
- `notebooks.audioOverviews` (Audio Overview generation)

Note on Video Overviews & MCP:
- As verified against official Google Cloud documentation (`discoveryengine.googleapis.com/v1alpha`),
  there is currently NO official API endpoint for NotebookLM Video Overviews and NO official
  first-party NotebookLM MCP server.
- Unofficial browser automation is intentionally excluded. When Enterprise licensing / Discovery Engine
  prerequisites are absent, `preflight_check()` reports the exact blocker cleanly so users use the
  ready-to-upload `notebooklm_packages/<id>/<id>_notebooklm_package.zip` + steering prompt workflow.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Callable


@dataclass
class NotebookLMConfig:
    """Connection settings for Google Cloud Gemini Notebook Enterprise API."""

    project_number: str = ""
    project_id: str = ""
    location: str = "global"
    endpoint_location: str = "global"
    access_token: str = ""

    @classmethod
    def from_env(cls) -> "NotebookLMConfig":
        return cls(
            project_number=os.environ.get("NOTEBOOKLM_PROJECT_NUMBER", "").strip(),
            project_id=os.environ.get("GOOGLE_CLOUD_PROJECT", "").strip(),
            location=os.environ.get("NOTEBOOKLM_LOCATION", "global").strip() or "global",
            endpoint_location=os.environ.get("NOTEBOOKLM_ENDPOINT_LOCATION", "global").strip() or "global",
            access_token=os.environ.get("GOOGLE_CLOUD_ACCESS_TOKEN", "").strip(),
        )


@dataclass
class PreflightStatus:
    """Result of checking GCP credentials, project number, and Discovery Engine API enablement."""

    gcloud_available: bool = False
    authenticated: bool = False
    project_id: str = ""
    project_number: str = ""
    discoveryengine_enabled: bool = False
    api_upload_ready: bool = False
    video_overview_api_supported: bool = False
    official_mcp_available: bool = False
    reasons: list[str] = field(default_factory=list)


def _run_gcloud(args: list[str]) -> tuple[int, str]:
    gcloud_exe = shutil.which("gcloud") or shutil.which("gcloud.cmd")
    if not gcloud_exe:
        return 127, "gcloud CLI not found on PATH"
    proc = subprocess.run(
        [gcloud_exe, *args],
        capture_output=True,
        text=True,
        timeout=20,
    )
    out = proc.stdout.strip() or proc.stderr.strip()
    return proc.returncode, out


def preflight_check(config: NotebookLMConfig | None = None) -> PreflightStatus:
    """Verify official Gemini Notebook Enterprise prerequisites non-destructively."""
    cfg = config or NotebookLMConfig.from_env()
    status = PreflightStatus(
        project_id=cfg.project_id,
        project_number=cfg.project_number,
        authenticated=bool(cfg.access_token),
    )

    has_gcloud = bool(shutil.which("gcloud") or shutil.which("gcloud.cmd"))
    status.gcloud_available = has_gcloud

    if not status.project_id and has_gcloud:
        rc, out = _run_gcloud(["config", "get-value", "project"])
        if rc == 0 and out and "(unset)" not in out:
            status.project_id = out

    if not status.project_number and status.project_id and has_gcloud:
        rc, out = _run_gcloud(["projects", "describe", status.project_id, "--format=value(projectNumber)"])
        if rc == 0 and out.isdigit():
            status.project_number = out

    if not status.authenticated and has_gcloud:
        rc, out = _run_gcloud(["auth", "print-access-token"])
        if rc == 0 and len(out) > 20:
            status.authenticated = True

    if status.project_id and status.authenticated and has_gcloud:
        rc, out = _run_gcloud([
            "services",
            "list",
            "--enabled",
            f"--project={status.project_id}",
            "--filter=config.name:discoveryengine.googleapis.com",
            "--format=value(config.name)",
        ])
        if rc == 0 and "discoveryengine.googleapis.com" in out:
            status.discoveryengine_enabled = True

    if not status.authenticated:
        status.reasons.append("Missing Google Cloud OAuth access token (`GOOGLE_CLOUD_ACCESS_TOKEN` or `gcloud auth login`).")
    if not status.project_number:
        status.reasons.append("Missing GCP `project_number` (`NOTEBOOKLM_PROJECT_NUMBER` or active gcloud project).")
    if not status.discoveryengine_enabled:
        status.reasons.append(
            "API `discoveryengine.googleapis.com` is not enabled on the active GCP project "
            "(also requires Gemini Notebook Enterprise license & `roles/discoveryengine.notebookLmUser`)."
        )

    status.reasons.append(
        "Official `discoveryengine.googleapis.com/v1alpha` provides Notebook & Source creation + Audio Overviews, "
        "NOT Video Overview generation; Video Overviews require manual 1-paste trigger of `02_video_overview_steering_prompt.txt` in Studio."
    )
    status.api_upload_ready = bool(status.authenticated and status.project_number and status.discoveryengine_enabled)
    return status


class GeminiNotebookEnterpriseClient:
    """Thin REST client for official Google Cloud Gemini Notebook Enterprise (`v1alpha`)."""

    def __init__(
        self,
        config: NotebookLMConfig,
        urlopen_fn: Callable[..., Any] | None = None,
    ) -> None:
        self.config = config
        self._urlopen = urlopen_fn or urllib.request.urlopen

    def _ensure_token(self) -> str:
        if self.config.access_token:
            return self.config.access_token
        rc, out = _run_gcloud(["auth", "print-access-token"])
        if rc == 0 and out:
            self.config.access_token = out
            return out
        raise RuntimeError("Unable to obtain Google Cloud access token for NotebookLM Enterprise API.")

    @property
    def _api_root(self) -> str:
        loc = self.config.endpoint_location
        return (
            f"https://{loc}-discoveryengine.googleapis.com/v1alpha/"
            f"projects/{self.config.project_number}/locations/{self.config.location}"
        )

    @property
    def _upload_root(self) -> str:
        loc = self.config.endpoint_location
        return (
            f"https://{loc}-discoveryengine.googleapis.com/upload/v1alpha/"
            f"projects/{self.config.project_number}/locations/{self.config.location}"
        )

    def _request_json(self, method: str, url: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        token = self._ensure_token()
        body = json.dumps(payload).encode("utf-8") if payload is not None else None
        req = urllib.request.Request(
            url=url,
            data=body,
            method=method,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json; charset=utf-8",
            },
        )
        with self._urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw) if raw.strip() else {}

    def create_notebook(self, title: str) -> dict[str, Any]:
        """POST .../notebooks -> creates an Enterprise NotebookLM notebook."""
        return self._request_json("POST", f"{self._api_root}/notebooks", {"title": title})

    def batch_create_text_sources(self, notebook_id: str, sources: list[tuple[str, str]]) -> dict[str, Any]:
        """POST .../notebooks/{id}/sources:batchCreate for inline text/markdown payloads."""
        user_contents = [
            {"textContent": {"sourceName": name, "content": content}}
            for name, content in sources
        ]
        return self._request_json(
            "POST",
            f"{self._api_root}/notebooks/{notebook_id}/sources:batchCreate",
            {"userContents": user_contents},
        )

    def upload_file_source(self, notebook_id: str, file_path: Path, mime_type: str) -> dict[str, Any]:
        """POST .../upload/v1alpha/.../sources:uploadFile using X-Goog-Upload-Protocol: raw."""
        token = self._ensure_token()
        data = file_path.read_bytes()
        req = urllib.request.Request(
            url=f"{self._upload_root}/notebooks/{notebook_id}/sources:uploadFile",
            data=data,
            method="POST",
            headers={
                "Authorization": f"Bearer {token}",
                "X-Goog-Upload-Protocol": "raw",
                "X-Goog-Upload-File-Name": file_path.name,
                "Content-Type": mime_type,
            },
        )
        with self._urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw) if raw.strip() else {}

    def create_audio_overview(self, notebook_id: str, episode_focus: str = "", language_code: str = "en") -> dict[str, Any]:
        """POST .../notebooks/{id}/audioOverviews (Audio Overview; Video Overview is Studio-only)."""
        payload: dict[str, Any] = {"languageCode": language_code}
        if episode_focus:
            payload["episodeFocus"] = episode_focus
        return self._request_json(
            "POST",
            f"{self._api_root}/notebooks/{notebook_id}/audioOverviews",
            payload,
        )

    def upload_package(
        self,
        package_dir: Path,
        create_audio: bool = False,
    ) -> dict[str, Any]:
        """Create a notebook and upload all supported files declared in package `manifest.json`."""
        manifest_path = package_dir / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        nb = self.create_notebook(f"LPH Tutorial - {manifest['title']}")
        notebook_id = nb.get("notebookId") or str(nb.get("name", "")).rsplit("/", 1)[-1]
        if not notebook_id:
            raise RuntimeError(f"Unexpected notebooks.create response without notebookId: {nb}")

        uploaded: list[dict[str, Any]] = []
        for src in manifest.get("sources", []):
            file_rel = src["file"]
            mime = src["mime_type"]
            src_path = package_dir / file_rel
            if src_path.is_file():
                res = self.upload_file_source(notebook_id, src_path, mime)
                uploaded.append({"file": file_rel, "mime_type": mime, "response": res})

        audio_res = None
        if create_audio:
            prompt_file = package_dir / manifest.get("steering_prompt_file", "02_video_overview_steering_prompt.txt")
            focus = prompt_file.read_text(encoding="utf-8")[:1500] if prompt_file.is_file() else ""
            audio_res = self.create_audio_overview(notebook_id, episode_focus=focus)

        return {
            "notebook_id": notebook_id,
            "notebook": nb,
            "uploaded_sources": uploaded,
            "audio_overview": audio_res,
            "manual_next_step": (
                f"Open NotebookLM Studio, select notebook {notebook_id}, and paste "
                f"`{manifest.get('steering_prompt_file')}` into Video Overview -> Customize."
            ),
        }


def format_preflight_report(status: PreflightStatus) -> str:
    """Format clear CLI diagnostics summarizing API readiness & downloadable package fallback."""
    return json.dumps(asdict(status), indent=2)

