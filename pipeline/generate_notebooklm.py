"""Generates beginner-friendly NotebookLM source packs, illustrated PDFs, and Video Overview steering prompts.

Outputs one self-contained downloadable folder + ZIP under `notebooklm_packages/<id>/`
for:
1. `universal-mt4-mt5-installation` (reusable beginner installation & troubleshooting tutorial)
2. Every tool in `tools.json` + key standalone modules in `TOOL_SPECS`
"""

from __future__ import annotations

import json
import mimetypes
import shutil
import zipfile
from pathlib import Path
from typing import Any

from .catalog import TOOL_SPECS, ToolCatalogSpec
from .generate_docs import build_universal_install_markdown
from .pdf_builder import WidescreenPdfDeck

LOGO_REL_PATH = Path("assets/brand/limitless_horizontal_whitetext_transparent.png")


def _mime_for(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".md":
        return "text/markdown"
    if ext == ".pdf":
        return "application/pdf"
    if ext == ".txt":
        return "text/plain"
    if ext == ".png":
        return "image/png"
    if ext in (".jpg", ".jpeg"):
        return "image/jpeg"
    guess, _ = mimetypes.guess_type(path.name)
    return guess or "application/octet-stream"


def _build_beginner_install_bullets(evidence: dict[str, Any]) -> list[str]:
    """Generate exact, unambiguous MT4/MT5 installation steps tailored to this tool."""
    folders = evidence.get("install_folders") or ["MQL4/Indicators/"]
    includes = evidence.get("custom_includes") or []
    web_urls = evidence.get("requires_webrequest_urls") or []
    presets = evidence.get("presets") or []
    templates = evidence.get("templates") or []

    steps = [
        "1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).",
        "2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.",
    ]
    if includes:
        steps.append(
            f"3. FIRST copy required `.mqh` headers ({', '.join(includes)}) into `Include/` matching your platform (`MQL4/Include` for MT4 or `MQL5/Include` for MT5)."
        )
    else:
        steps.append("3. Open your target `MQL4/` or `MQL5/` subfolder inside the opened Data Folder.")

    steps.append(
        f"4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `{', '.join(folders)}`."
    )
    if presets:
        sample = ", ".join(p["filename"] for p in presets[:4])
        steps.append(f"5. Copy `.set` preset files ({sample}) into `Presets/` (`MQL4/Presets` or `MQL5/Presets`).")
    if templates:
        steps.append("6. For `.tpl` templates (MT4 only), copy `.tpl` files into `<MT4 Data Folder>/templates/` (NOT inside `MQL4/`).")
    if web_urls:
        steps.append(
            f"7. Open Tools -> Options -> Expert Advisors, enable 'Allow WebRequest for listed URL', and add: {', '.join(web_urls)}."
        )
    steps.append("Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.")
    return steps


def _render_notebooklm_source_md(
    spec: ToolCatalogSpec,
    evidence: dict[str, Any],
) -> str:
    """Create a rich, narrative-ready Markdown source specifically optimized for NotebookLM video synthesis."""
    exec_mode = (
        "ACTIVE ORDER / HEDGE EXECUTION EA -- verify in Strategy Tester & Demo before enabling AutoTrading on live funds."
        if evidence["places_orders_in_code"]
        else "PURE DECISION SUPPORT / ANALYTICS -- Places ZERO automatic trades or orders."
    )
    lines: list[str] = [
        f"# Limitless PH Tutorial Source: {spec.title}",
        "",
        "## 1. Quick Identity Card (What You Are Installing)",
        f"- **Tool Name:** {spec.title}",
        f"- **Role:** {spec.short_role}",
        f"- **Version & Platforms:** `{evidence.get('version', 'Current')}` (`{evidence.get('platform', '')}`)",
        f"- **Download Package:** `{evidence.get('fileUrl', '')}` (`{evidence.get('fileSize', '')}`)",
        f"- **Supported Markets:** {spec.primary_markets}",
        f"- **Recommended Timeframes:** {spec.primary_timeframes}",
        f"- **Safety & Execution Classification:** {exec_mode}",
        f"- **Required MetaTrader Folder(s):** `{', '.join(evidence.get('install_folders') or ['Indicators / Experts'])}`",
        "",
        "## 2. Beginner Concept: Why Traders Use This Tool",
        spec.beginner_summary,
        "",
        f"**Who should use it:** {spec.target_audience}",
        "",
        "### Core Engine Capabilities (Verified in Source Code)",
    ]
    lines.extend(f"- {b}" for b in spec.how_it_works_bullets)
    lines.append("")

    if spec.screenshots:
        lines.append("## 3. Visual Chart Walkthrough (What Appears on Screen)")
        for idx, shot in enumerate(spec.screenshots, start=1):
            fname = Path(shot.rel_path).name
            lines.extend([
                f"### Screen {idx}: `{fname}`",
                f"- **Visual Focus:** {shot.caption}",
                f"- **Image Reference (included in PDF & screenshots folder):** `screenshots/{fname}`",
                "",
            ])

    lines.append("## 4. Exact Beginner Installation Steps (MT4 & MT5)")
    lines.extend(_build_beginner_install_bullets(evidence))
    lines.append("")

    # Highlight primary modules and platform differences
    if evidence.get("platform_parity_notes"):
        lines.append("## 5. MT4 vs MT5 Parity Differences (Important Honest Disclosure)")
        lines.extend(f"- {n}" for n in evidence["platform_parity_notes"])
        lines.append("")

    lines.append("## 6. Key Configuration Parameters & Verified Preset Examples")
    primary_srcs = [s for s in evidence.get("sources", []) if s.get("inputs")][:2]
    if primary_srcs:
        for src in primary_srcs:
            lines.append(f"### Configuration Inputs for `{src['filename']}` ({src['platform']})")
            lines.append(f"Role: {src['classification']} | Total configurable inputs: {len(src['inputs'])}")
            lines.append("")
            for inp in src["inputs"][:16]:
                note = f" -- {inp['comment']}" if inp.get("comment") else ""
                lines.append(f"- `{inp['name']}` (`{inp['type_name']}` = `{inp['default']}`){note}")
            lines.append("")
    else:
        lines.append("- Pre-configured templates and visual overlays apply directly with default parameters.")
        lines.append("")

    if evidence.get("presets"):
        lines.append("### Verified `.set` Presets Ready to Load")
        for pre in evidence["presets"][:10]:
            kv_preview = ", ".join(f"{k}={v}" for k, v in list(pre["values"].items())[:5])
            lines.append(f"- **`{pre['filename']}`**: {kv_preview}")
        lines.append("")

    lines.append("## 7. Best Practices & Common Beginner Mistakes to Avoid")
    lines.extend(f"- {tip}" for tip in spec.best_practices_bullets)
    for warn in spec.warnings_and_honest_notes:
        lines.append(f"- **Honest Note:** {warn}")
    lines.append("- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.")
    lines.append("")
    return "\n".join(lines)


def _render_steering_prompt(
    spec: ToolCatalogSpec,
    evidence: dict[str, Any],
) -> str:
    """Create a dedicated NotebookLM Video Overview custom steering prompt for Limitless PH tutorials."""
    install_dirs = ", ".join(evidence.get("install_folders") or ["MQL4/Indicators / MQL5/Indicators"])
    web_urls = ", ".join(evidence.get("requires_webrequest_urls") or [])
    includes = ", ".join(evidence.get("custom_includes") or [])
    safety_line = (
        "State up front that this is an ACTIVE trade/hedge management EA and must be tested in Strategy Tester & Demo before live use."
        if evidence["places_orders_in_code"]
        else "State clearly up front that this tool is NON-TRADING DECISION SUPPORT -- it places ZERO automatic orders."
    )
    shot_hints = "; ".join(f"{Path(s.rel_path).name}: {s.caption}" for s in spec.screenshots[:3]) or "Show dark institutional MetaTrader charts and clean callout diagrams."
    presets_hint = ", ".join(p["filename"] for p in evidence.get("presets", [])[:4])

    prompt_lines = [
        f"Create a clear, beginner-friendly, institutional-style Limitless PH video tutorial explaining '{spec.title}'.",
        "",
        "AUDIENCE & TONE:",
        f"- Target viewer: {spec.target_audience}",
        "- Tone: Calm, precise, mentor-style (clear English, dark institutional Limitless PH branding). No hype, no clickbait, no lamborghini promises.",
        "",
        "REQUIRED STRUCTURE & VISUAL STORYBOARD:",
        f"1. Hook & Problem (0:00-0:30): Explain why traders struggle without objective context on {spec.primary_markets} ({spec.primary_timeframes}), and introduce {spec.title} as the structured solution.",
        f"2. Safety & Architecture Disclosure: {safety_line}",
        f"3. On-Screen Walkthrough: Walk step-by-step through the exact panels/levels shown in the uploaded illustrated PDF and screenshots ({shot_hints}). Explain in plain English how a beginner reads each number or zone.",
        f"4. Exact Installation Guide: Show beginners cleanly where files go (`{install_dirs}`)" + (f", remind them to copy `{includes}` into `Include/` first" if includes else "") + (f", and show adding WebRequest URLs (`{web_urls}`) in Tools -> Options -> Expert Advisors." if web_urls else "."),
        "5. Configuration & Market Examples: Highlight recommended timeframes/markets" + (f" and walk through loading `.set` presets ({presets_hint})." if presets_hint else " and verified key settings from the source table."),
        "6. Honest Caveats & Close: Summarize 2-3 common beginner mistakes (wrong folder, small sample sizes, treating context overlays as blind entry arrows) and point viewers to download the updated ZIP at Limitless PH Tools.",
        "",
        "STRICT FACTUALITY RULES:",
        "- Use ONLY metrics, parameter names, defaults, version labels, and capabilities verified in the attached sources.",
        "- Do NOT invent win rates, backtest returns, dollar profits, or guaranteed outcomes.",
    ]
    if evidence.get("platform_parity_notes"):
        prompt_lines.append(f"- Explicitly mention MT4 vs MT5 differences: {evidence['platform_parity_notes'][0]}")

    return "\n".join(prompt_lines) + "\n"


def _render_illustrated_pdf(
    out_pdf: Path,
    repo_root: Path,
    spec: ToolCatalogSpec,
    evidence: dict[str, Any],
) -> Path:
    """Build a multi-page 16:9 dark-navy illustrated PDF embedding screenshots, install steps, and inputs."""
    logo_path = repo_root / LOGO_REL_PATH
    deck = WidescreenPdfDeck(title=spec.title, logo_path=logo_path)

    exec_badge = "ACTIVE ORDER / HEDGE EA" if evidence["places_orders_in_code"] else "NON-TRADING ANALYTICS"
    deck.add_title_slide(
        subtitle=spec.short_role,
        badges=[
            f"Platform: {evidence.get('platform', 'MT4 / MT5')}",
            f"Version: {evidence.get('version', 'Current')}",
            exec_badge,
        ],
        overview=spec.beginner_summary + " " + " ".join(spec.how_it_works_bullets[:2]),
        metadata_rows=[
            ("Primary Markets", spec.primary_markets),
            ("Timeframes", spec.primary_timeframes),
            ("MetaTrader Folder(s)", ", ".join(evidence.get("install_folders") or ["Indicators"])),
            ("Archive", f"{Path(evidence.get('archive_path', '')).name} ({evidence.get('fileSize', '')})"),
            ("Safety Classification", "Executes Orders (Verify on Demo)" if evidence["places_orders_in_code"] else "Read-Only -- Zero Orders"),
        ],
    )

    for idx, shot in enumerate(spec.screenshots[:4], start=1):
        img_file = repo_root / shot.rel_path
        side_bullets = []
        if idx == 1:
            side_bullets = list(spec.how_it_works_bullets[:4])
        else:
            side_bullets = list(spec.best_practices_bullets[:4])
        if evidence.get("platform_parity_notes"):
            side_bullets.append(evidence["platform_parity_notes"][0])
        deck.add_screenshot_slide(
            heading=f"Visual Walkthrough #{idx}: Reading the Chart & Panel",
            image_path=img_file,
            caption=shot.caption,
            bullets=side_bullets,
        )

    deck.add_bullet_slide(
        tag="INSTALLATION & BEST PRACTICES",
        heading="Step-by-Step MetaTrader Setup & Safe Usage",
        left_title="Exact Installation Checklist",
        left_bullets=_build_beginner_install_bullets(evidence),
        right_title="Best Practices & Honest Warnings",
        right_bullets=list(spec.best_practices_bullets[:3]) + list(spec.warnings_and_honest_notes[:3]),
    )

    # Settings table slide from verified source inputs
    rows: list[list[str]] = []
    for src in evidence.get("sources", [])[:2]:
        for inp in src.get("inputs", [])[:14]:
            rows.append([
                inp["name"],
                inp["type_name"],
                str(inp["default"]),
                inp.get("comment") or f"{src['platform']} ({inp['section']})",
            ])
            if len(rows) >= 12:
                break
        if len(rows) >= 12:
            break

    if rows:
        preset_note = (
            "Included Presets: " + ", ".join(p["filename"] for p in evidence.get("presets", [])[:4])
            if evidence.get("presets")
            else "Copy compiled .ex4/.ex5 binaries directly into MetaTrader Data Folder."
        )
        deck.add_table_slide(
            tag="VERIFIED CONFIGURATION EXAMPLES",
            heading="Key Input Parameters & Defaults (Extracted from Source)",
            headers=["Input Parameter", "Type", "Default", "Role / Source Context"],
            rows=rows,
            note=preset_note,
        )

    return deck.write(out_pdf)


def _generate_universal_guide_package(
    repo_root: Path,
    pkg_dir: Path,
    quick_install_md: str,
) -> dict[str, Any]:
    """Generate dedicated NotebookLM package for the Universal MT4 & MT5 Installation Guide."""
    pkg_dir.mkdir(parents=True, exist_ok=True)
    src_md = pkg_dir / "01_source_universal-mt4-mt5-installation.md"
    src_md.write_text(quick_install_md, encoding="utf-8")

    # Illustrated PDF using representative screenshots from assets
    logo_path = repo_root / LOGO_REL_PATH
    deck = WidescreenPdfDeck(
        title="Limitless PH Universal MT4 & MT5 Installation Guide",
        logo_path=logo_path,
    )
    deck.add_title_slide(
        subtitle="Exact Data Folder Mapping: Indicators vs Experts, Include Headers, WebRequest, Presets & Templates",
        badges=["MT4 & MT5", "Beginner Onboarding", "Folder Checklist"],
        overview=(
            "Prevents 95% of setup mistakes by showing exact destinations inside MetaTrader's Data Folder. "
            "Covers Indicators vs non-trading Expert Advisors, platform-specific .mqh includes, WebRequest URL whitelisting, "
            ".set presets, .tpl chart templates, and Market Watch history checks."
        ),
        metadata_rows=[
            ("Indicators Destination", "MQL4/Indicators/  or  MQL5/Indicators/"),
            ("Experts Destination", "MQL4/Experts/  or  MQL5/Experts/"),
            ("Include Headers", "MQL4/Include/  or  MQL5/Include/ (NEVER cross-mix)"),
            ("Presets & Templates", "Presets/*.set in MQL*/Presets/  |  MT4 *.tpl in <Data>/templates/"),
        ],
    )
    sample_shots = [
        (
            "MT4 Indicator Workspace Example (LPH Scanners & Tradability)",
            repo_root / "assets/screenshots/lph-mt4-complete-suite/all_scanners_radar_tradability.png",
            "Custom Indicators (`Quant Radar`, `LPH4`, `MacroTechnical`, `Manual Tradability`) live in MQL4/Indicators or MQL5/Indicators.",
            [
                "Install `.mqh` headers into Include/ BEFORE loading MacroTechnical tools.",
                "Populate Market Watch (`Ctrl+M`) so multi-pair scanners can resolve broker symbol names.",
                "Right-click Navigator -> Refresh after copying compiled `.ex4`/`.ex5` files.",
            ],
        ),
        (
            "Expert-Format Analytics Dashboard Example (Pain Risk & PAXG API)",
            repo_root / "assets/screenshots/lph-paxg-orderbook-dashboard/paxg_binance_orderbook_xauusd_h1.png",
            "Live API EAs (`PAXG OrderBook EA`, `MacroBridge_EA`) and OnTick dashboards (`GoldRetrace`, `Pain Risk`) go in Experts/.",
            [
                "Wait! Even read-only tools using OnTick() or WebRequest belong in Experts/, NOT Indicators/.",
                "Enable Tools -> Options -> Expert Advisors -> Allow WebRequest for https://api.binance.com when using PAXG live API.",
                "Check each dashboard's banner to confirm zero automatic trading before clicking AutoTrading.",
            ],
        ),
    ]
    shots_out_dir = pkg_dir / "screenshots"
    shots_out_dir.mkdir(exist_ok=True)
    copied_shots: list[dict[str, str]] = []
    for heading, img_p, cap, bullets in sample_shots:
        if img_p.is_file():
            shutil.copy2(img_p, shots_out_dir / img_p.name)
            copied_shots.append({"file": f"screenshots/{img_p.name}", "caption": cap, "mime_type": _mime_for(img_p)})
        deck.add_screenshot_slide(heading=heading, image_path=img_p, caption=cap, bullets=bullets)

    deck.add_bullet_slide(
        tag="SETUP & TROUBLESHOOTING",
        heading="5-Step Install & Common Mistakes Fixed",
        left_title="Clean Installation Sequence",
        left_bullets=[
            "1. Extract the downloaded ZIP completely to a normal folder first.",
            "2. Open MetaTrader -> File -> Open Data Folder.",
            "3. Copy Include/*.mqh FIRST into MQL4/Include or MQL5/Include.",
            "4. Copy Indicators/* into MQL*/Indicators/ and Experts/* into MQL*/Experts/.",
            "5. Copy *.set into MQL*/Presets/, and MT4 *.tpl into top-level templates/ folder.",
            "6. Click Navigator -> Refresh or restart MetaTrader.",
        ],
        right_title="Quick Troubleshooting",
        right_bullets=[
            "Tool invisible under Indicators? Check INSTALL_README — GoldRetrace, Pain Dashboard, and PAXG Cluster EA belong in Experts/.",
            "MT5 header compile error (`StringGetChar`)? Replace with the updated MQL5-safe LPH_MacroTechnical_Core.mqh (`36.8 KB`).",
            "Empty multi-pair rows? Right-click Market Watch -> Show All, and open charts briefly to backfill history.",
            "PAXG API not updating? Whitelist Binance REST URLs in Tools -> Options -> Expert Advisors.",
        ],
    )
    pdf_path = deck.write(pkg_dir / "01_source_universal-mt4-mt5-installation_illustrated.pdf")

    prompt_path = pkg_dir / "02_video_overview_steering_prompt.txt"
    prompt_path.write_text(
        (
            "Create a crystal-clear, beginner-friendly Limitless PH onboarding video for installing ANY Limitless PH tool on MetaTrader 4 & MetaTrader 5.\n\n"
            "STORYBOARD & TEACHING GOALS:\n"
            "1. Intro (0:00-0:25): Reassure beginners that installing MT4/MT5 tools takes 2 minutes once you know the 4 Data Folder destinations.\n"
            "2. File -> Open Data Folder Walkthrough: Contrast MQL4/MQL5 subfolders (`Indicators/`, `Experts/`, `Include/`, `Presets/`) plus top-level MT4 `templates/`.\n"
            "3. Crucial Clarification: Explain clearly why non-trading dashboards (`GoldRetrace`, `Pain Risk Dashboard`, `ExtensionMap`, `PAXG Cluster EA`) live in `Experts/` (OnTick/WebRequest) yet place ZERO trades.\n"
            "4. WebRequest & Presets: Walk through Tools -> Options -> Expert Advisors -> Allow WebRequest and loading `.set` files via Inputs -> Load.\n"
            "5. Troubleshooting Close: Explain the top 3 fixes (Include headers first, MT4 vs MT5 `.tpl` non-interchangeability, Navigator Refresh).\n\n"
            "STRICT RULES: Follow only facts in the attached source docs; clean Limitless PH mentor tone; no profit claims.\n"
        ),
        encoding="utf-8",
    )

    readme_path = pkg_dir / "README_HOW_TO_PRODUCE_VIDEO.md"
    readme_path.write_text(
        (
            "# How to Produce the Universal Installation Tutorial in NotebookLM\n\n"
            "1. Open [Google NotebookLM](https://notebooklm.google.com/) and create a notebook titled `LPH Tutorial - Universal MT4 & MT5 Installation`.\n"
            "2. Upload `01_source_universal-mt4-mt5-installation_illustrated.pdf` (and optionally `01_source_universal-mt4-mt5-installation.md` + `screenshots/*`).\n"
            "3. In Studio -> **Video Overview** -> Customize, paste the full prompt from `02_video_overview_steering_prompt.txt` and generate.\n"
        ),
        encoding="utf-8",
    )

    manifest = {
        "id": "universal-mt4-mt5-installation",
        "title": "Universal MT4 & MT5 Installation & Troubleshooting Guide",
        "sources": [
            {"file": src_md.name, "mime_type": "text/markdown"},
            {"file": pdf_path.name, "mime_type": "application/pdf"},
            *copied_shots,
        ],
        "steering_prompt_file": prompt_path.name,
        "download_zip": "universal-mt4-mt5-installation_notebooklm_package.zip",
    }
    (pkg_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    out_zip = pkg_dir / manifest["download_zip"]
    _zip_package_dir(pkg_dir, out_zip)
    return manifest


def _zip_package_dir(pkg_dir: Path, out_zip: Path) -> None:
    """Bundle all package files (excluding prior ZIP itself) into a clean downloadable ZIP."""
    tmp = out_zip.with_suffix(".zip.tmp")
    with zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for f in sorted(pkg_dir.rglob("*")):
            if f.is_file() and f != out_zip and f != tmp:
                zf.write(f, arcname=f"{pkg_dir.name}/{f.relative_to(pkg_dir).as_posix()}")
    if out_zip.exists():
        out_zip.unlink()
    tmp.rename(out_zip)


def generate_all_notebooklm_packages(repo_root: Path) -> list[dict[str, Any]]:
    """Build all per-tool and universal NotebookLM tutorial packages under `notebooklm_packages/`."""
    out_root = repo_root / "notebooklm_packages"
    out_root.mkdir(parents=True, exist_ok=True)
    quick_install_md = build_universal_install_markdown()
    gen_dir = repo_root / "docs" / "generated"

    manifests: list[dict[str, Any]] = []
    manifests.append(
        _generate_universal_guide_package(
            repo_root=repo_root,
            pkg_dir=out_root / "universal-mt4-mt5-installation",
            quick_install_md=quick_install_md,
        )
    )

    for tool_id, spec in TOOL_SPECS.items():
        ev_file = gen_dir / f"{tool_id}.evidence.json"
        if not ev_file.is_file():
            continue
        evidence = json.loads(ev_file.read_text(encoding="utf-8"))
        manifest = generate_single_notebooklm_package(
            repo_root=repo_root,
            tool_id=tool_id,
            evidence=evidence,
            out_pkg_dir=out_root / tool_id,
            quick_install_md=quick_install_md,
            update_index=False,
        )
        manifests.append(manifest)

    return _write_notebooklm_index(out_root, manifests)


def generate_single_notebooklm_package(
    repo_root: Path,
    tool_id: str,
    *,
    evidence: dict[str, Any] | None = None,
    out_pkg_dir: Path | None = None,
    quick_install_md: str | None = None,
    update_index: bool = True,
) -> dict[str, Any]:
    """Generate/update the NotebookLM tutorial package for a single tool without rebuilding others."""
    if tool_id not in TOOL_SPECS:
        raise KeyError(f"Unknown tool_id: {tool_id}")
    spec = TOOL_SPECS[tool_id]
    if evidence is None:
        ev_file = repo_root / "docs" / "generated" / f"{tool_id}.evidence.json"
        evidence = json.loads(ev_file.read_text(encoding="utf-8"))
    if quick_install_md is None:
        quick_install_md = build_universal_install_markdown()

    out_root = repo_root / "notebooklm_packages"
    pkg_dir = out_pkg_dir or (out_root / tool_id)
    pkg_dir.mkdir(parents=True, exist_ok=True)

    shots_dir = pkg_dir / "screenshots"
    if shots_dir.exists():
        shutil.rmtree(shots_dir)
    shots_dir.mkdir(parents=True, exist_ok=True)
    shot_entries: list[dict[str, str]] = []
    for s in spec.screenshots:
        src_img = repo_root / s.rel_path
        if src_img.is_file():
            dst_img = shots_dir / src_img.name
            shutil.copy2(src_img, dst_img)
            shot_entries.append({
                "file": f"screenshots/{src_img.name}",
                "caption": s.caption,
                "mime_type": _mime_for(dst_img),
            })

    src_md = pkg_dir / f"01_source_{tool_id}.md"
    src_md.write_text(_render_notebooklm_source_md(spec, evidence), encoding="utf-8")

    install_md = pkg_dir / "install_quickstart.md"
    install_md.write_text(quick_install_md, encoding="utf-8")

    pdf_path = _render_illustrated_pdf(
        out_pdf=pkg_dir / f"01_source_{tool_id}_illustrated.pdf",
        repo_root=repo_root,
        spec=spec,
        evidence=evidence,
    )

    prompt_path = pkg_dir / "02_video_overview_steering_prompt.txt"
    prompt_path.write_text(_render_steering_prompt(spec, evidence), encoding="utf-8")

    readme_path = pkg_dir / "README_HOW_TO_PRODUCE_VIDEO.md"
    readme_path.write_text(
        (
            f"# Producing the NotebookLM Video Overview: {spec.title}\n\n"
            "## Option A — Recommended Beginner-Friendly Upload (Fastest)\n"
            f"1. Open [NotebookLM](https://notebooklm.google.com/) and create notebook: `LPH Tutorial - {spec.title}`.\n"
            f"2. Upload `{pdf_path.name}` + `{src_md.name}` (plus `{install_md.name}` if you want deep setup Q&A).\n"
            "3. Optionally also upload raw images inside `screenshots/` for zoomed panel narration.\n"
            f"4. Open **Studio -> Video Overview -> Customize** and paste the entire prompt in `{prompt_path.name}`.\n\n"
            "## Option B — Official Enterprise API Source Sync\n"
            f"Run `python -m pipeline.build_all --upload-notebooklm --tool-id {tool_id}` once Google Cloud `discoveryengine.googleapis.com` + Gemini Notebook Enterprise licensing are enabled on your GCP project.\n"
        ),
        encoding="utf-8",
    )

    zip_name = f"{tool_id}_notebooklm_package.zip"
    manifest = {
        "id": tool_id,
        "title": spec.title,
        "platform": evidence.get("platform", ""),
        "version": evidence.get("version", ""),
        "places_orders_in_code": bool(evidence.get("places_orders_in_code")),
        "sources": [
            {"file": src_md.name, "mime_type": "text/markdown"},
            {"file": pdf_path.name, "mime_type": "application/pdf"},
            {"file": install_md.name, "mime_type": "text/markdown"},
            *shot_entries,
        ],
        "steering_prompt_file": prompt_path.name,
        "download_zip": zip_name,
    }
    (pkg_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    _zip_package_dir(pkg_dir, pkg_dir / zip_name)

    if update_index:
        ordered: list[dict[str, Any]] = []
        uni_m = out_root / "universal-mt4-mt5-installation" / "manifest.json"
        if uni_m.is_file():
            ordered.append(json.loads(uni_m.read_text(encoding="utf-8")))
        for tid in TOOL_SPECS:
            tm = out_root / tid / "manifest.json"
            if tm.is_file():
                ordered.append(json.loads(tm.read_text(encoding="utf-8")))
        _write_notebooklm_index(out_root, ordered)

    return manifest


def _write_notebooklm_index(out_root: Path, manifests: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Write `notebooklm_packages/index.json` and `README.md`."""
    (out_root / "index.json").write_text(json.dumps(manifests, indent=2), encoding="utf-8")
    idx_md = [
        "# Limitless PH NotebookLM Production Packages",
        "",
        "Each folder below contains a complete, ready-to-upload NotebookLM tutorial package (beginner Markdown source, 16:9 illustrated PDF with verified screenshots, Video Overview steering prompt, raw screenshots, and downloadable `.zip`).",
        "",
        "| Package ID | Title | Platform / Version | Downloadable Studio Package | Steering Prompt |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for m in manifests:
        pid = m["id"]
        plat = f"{m.get('platform', 'MT4 / MT5')} {m.get('version', '')}".strip()
        idx_md.append(
            f"| `{pid}` | {m['title']} | {plat} | [`{m['download_zip']}`](./{pid}/{m['download_zip']}) | [`prompt`](./{pid}/{m['steering_prompt_file']}) |"
        )
    idx_md.append("")
    (out_root / "README.md").write_text("\n".join(idx_md), encoding="utf-8")
    return manifests

