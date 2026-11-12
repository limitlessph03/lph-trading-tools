"""Unified CLI for rebuilding LPH tool downloads, verified docs, and NotebookLM packages.

Examples:
    python -m pipeline.build_all                     # Rebuild docs + NotebookLM packages from current files/tools.json
    python -m pipeline.build_all --repack            # Also rebuild downloadable ZIPs from local MetaTrader/repo sources & update tools.json
    python -m pipeline.build_all --check-api         # Run official Gemini Notebook Enterprise API preflight diagnostics
    python -m pipeline.build_all --upload-notebooklm --tool-id lph-trendfib-volume-confluence
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .generate_docs import generate_all_documentation
from .generate_notebooklm import generate_all_notebooklm_packages
from .notebooklm_api import (
    GeminiNotebookEnterpriseClient,
    NotebookLMConfig,
    format_preflight_report,
    preflight_check,
)
from .package_tools import build_all_packages_and_update_tools_json


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m pipeline.build_all",
        description="Limitless PH Trading Tools packaging, verified documentation & NotebookLM pipeline.",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory (defaults to lph-trading-tools root).",
    )
    parser.add_argument(
        "--repack",
        action="store_true",
        help="Rebuild release ZIP archives from MetaTrader terminals / Downloads & update tools.json.",
    )
    parser.add_argument(
        "--docs-only",
        action="store_true",
        help="Only regenerate evidence JSONs and Markdown docs.",
    )
    parser.add_argument(
        "--check-api",
        action="store_true",
        help="Check official Google Cloud Gemini Notebook Enterprise API readiness and exit.",
    )
    parser.add_argument(
        "--upload-notebooklm",
        action="store_true",
        help="Upload a generated NotebookLM package via official Gemini Notebook Enterprise REST API.",
    )
    parser.add_argument(
        "--tool-id",
        default="universal-mt4-mt5-installation",
        help="Package ID under notebooklm_packages/ to upload with --upload-notebooklm.",
    )
    parser.add_argument(
        "--create-audio",
        action="store_true",
        help="Also trigger Audio Overview generation during --upload-notebooklm.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    repo_root: Path = args.repo_root.resolve()

    if args.check_api:
        status = preflight_check()
        print(format_preflight_report(status))
        return 0 if status.api_upload_ready else 0

    if args.upload_notebooklm:
        pkg_dir = repo_root / "notebooklm_packages" / args.tool_id
        if not (pkg_dir / "manifest.json").is_file():
            print(f"[ERROR] Package manifest not found at {pkg_dir / 'manifest.json'}. Run build first.", file=sys.stderr)
            return 2
        status = preflight_check()
        if not status.api_upload_ready:
            print("[FALLBACK] Official Gemini Notebook Enterprise API upload is not enabled/licensed on this GCP project.")
            print(format_preflight_report(status))
            print(f"\nReady-to-upload downloadable package: {pkg_dir / (args.tool_id + '_notebooklm_package.zip')}")
            print(f"Video Overview steering prompt:        {pkg_dir / '02_video_overview_steering_prompt.txt'}")
            return 0
        cfg = NotebookLMConfig.from_env()
        cfg.project_id = cfg.project_id or status.project_id
        cfg.project_number = cfg.project_number or status.project_number
        client = GeminiNotebookEnterpriseClient(cfg)
        result = client.upload_package(pkg_dir, create_audio=args.create_audio)
        print(json.dumps(result, indent=2))
        return 0

    if args.repack:
        tools = build_all_packages_and_update_tools_json(repo_root)
        print(f"[repack] Rebuilt release ZIP packages and updated tools.json ({len(tools)} entries).")

    evs = generate_all_documentation(repo_root)
    print(f"[docs] Generated evidence JSON & verified Markdown documentation for {len(evs)} tools.")

    if not args.docs_only:
        manifests = generate_all_notebooklm_packages(repo_root)
        print(f"[notebooklm] Generated {len(manifests)} downloadable NotebookLM packages & Video Overview prompts.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

