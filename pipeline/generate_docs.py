"""Verified documentation & evidence generator reading directly from rebuilt release ZIPs.

Produces:
- `docs/generated/<tool_id>.evidence.json` (machine-verified MQL/preset/template facts)
- `docs/guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md` (universal setup & troubleshooting)
- `docs/tools/<tool_id>.md` (accurate per-tool reference & installation docs)
- `docs/INDEX.md` (complete catalog summary)
"""

from __future__ import annotations

import json
import zipfile
from pathlib import Path
from typing import Any

from .catalog import TOOL_SPECS, ToolCatalogSpec
from .extract_evidence import extract_tool_evidence, write_evidence_json

# Filter patterns used when a guide focuses on a slice inside a shared bundle ZIP
_STANDALONE_FILTERS: dict[str, tuple[str, ...]] = {
    "lph-multi-pair-quant-radar": ("multi-pair_quant_radar", "quant_radar"),
    "lph-manual-tradability-advisor": ("manual_tradability", "tradability"),
    "lph-mt4-indicator-library": ("lph institutional indicators/", "lph_macrotechnical_core.mqh", ".set"),
    "lph-analysis-risk-utilities": (
        "pain_risk",
        "hedge_recovery",
        "portfolio_pain",
        "manual_tradability",
        "tradability",
        "trademanager",
        "hedge_risk_manager",
        "dynamic_pl_audit",
    ),
    "lph-institutional-templates": (".tpl",),
}


def _zip_path_from_tool(repo_root: Path, tool_entry: dict[str, Any]) -> Path:
    """Resolve local repo ZIP path corresponding to a tools.json fileUrl."""
    url = str(tool_entry.get("fileUrl", ""))
    filename = url.rsplit("/", 1)[-1].replace("%20", " ")
    candidate = repo_root / "files" / filename
    if candidate.is_file():
        return candidate
    root_candidate = repo_root / filename
    if root_candidate.is_file():
        return root_candidate
    raise FileNotFoundError(f"Could not find local ZIP matching {url} for tool {tool_entry['id']}")


def _collect_zip_artifacts(
    zip_path: Path,
    name_filter: tuple[str, ...] | None = None,
) -> tuple[dict[str, bytes], dict[str, bytes], dict[str, bytes], set[str]]:
    """Read MQL sources, .set presets, .tpl templates, and compiled binary stems from a ZIP."""
    sources: dict[str, bytes] = {}
    presets: dict[str, bytes] = {}
    templates: dict[str, bytes] = {}
    compiled: set[str] = set()

    with zipfile.ZipFile(zip_path, "r") as zf:
        for arc in sorted(zf.namelist()):
            if arc.endswith("/"):
                continue
            base = Path(arc).name
            lower_arc = arc.lower()
            lower = base.lower()
            if name_filter and not any(tok in lower_arc or tok in lower for tok in name_filter):
                continue
            if lower.endswith((".mq4", ".mq5")):
                sources[base] = zf.read(arc)
            elif lower.endswith((".ex4", ".ex5")):
                compiled.add(base)
            elif lower.endswith(".set"):
                presets[base] = zf.read(arc)
            elif lower.endswith(".tpl"):
                templates[base] = zf.read(arc)

    return sources, presets, templates, compiled


def build_universal_install_markdown() -> str:
    """Return authoritative universal MT4 & MT5 installation guide Markdown."""
    return """# Universal Installation & Configuration Guide (MT4 & MT5)

Limitless PH tools fall into **four distinct MetaTrader file categories**. Putting an Expert Advisor into `Indicators/` (or an Indicator into `Experts/`) is the #1 reason tools fail to attach or appear greyed out. Always follow the folder rules inside each tool's `INSTALL_README.txt`.

---

## 1. Know Where Each File Belongs

| Package Subfolder / Extension | MetaTrader 4 Destination | MetaTrader 5 Destination | Purpose |
| :--- | :--- | :--- | :--- |
| `Indicators/` (`.mq4`, `.ex4`, `.mq5`, `.ex5`) | `<MT4 Data Folder>/MQL4/Indicators/` | `<MT5 Data Folder>/MQL5/Indicators/` | Custom chart overlays, oscillators, Zones, TrendFib, Multi-Scanners |
| `Experts/` (`.mq4`, `.ex4`, `.mq5`, `.ex5`) | `<MT4 Data Folder>/MQL4/Experts/` | `<MT5 Data Folder>/MQL5/Experts/` | Dashboards using `OnTick()` (GoldRetrace, Pain Risk, PAXG OrderBook EA, Hedge Guard) |
| `Include/` (`.mqh`) | `<MT4 Data Folder>/MQL4/Include/` | `<MT5 Data Folder>/MQL5/Include/` | Shared libraries (`LPH_MacroTechnical_Core.mqh`, `LPH_MQL4Compat.mqh`) |
| `Presets/` (`.set`) | `<MT4 Data Folder>/MQL4/Presets/` | `<MT5 Data Folder>/MQL5/Presets/` | Saved input configurations tuned by asset class |
| `Templates/` (`.tpl`) | `<MT4 Data Folder>/templates/` | `<MT5 Data Folder>/Profiles/Templates/` | Saved chart layouts (**NOTE: MT4 & MT5 `.tpl` files are NOT interchangeable**) |

> **Important Rule on Non-Trading Expert Advisors (`Experts/`):**
> Several Limitless PH tools (`LPH_GoldRetrace_Context`, `LPH_Open_Position_Pain_Risk_Dashboard`, `LPH_ExtensionProbabilityMap_EA`, `LPH_MacroBridge_EA`, `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE`) are packaged in `Experts/` because they use MetaTrader's timer/tick loop or `WebRequest`. **They place ZERO trades.** Only `LPH_ComputationalHedgeGuard`, `LPH_TradeManager_Panel`, and `LPH_Weekend_Open_Pending` execute/manage orders when enabled.

---

## 2. Step-by-Step Installation (Beginner Checklist)

1. **Download and extract** the `.zip` archive to a normal desktop/Downloads folder first (do not open files directly inside the compressed ZIP preview).
2. Inside MetaTrader 4 or MetaTrader 5, click **File -> Open Data Folder**.
3. If the ZIP contains an **`Include/`** folder (`.mqh` files), copy those `.mqh` files into `MQL4/Include/` or `MQL5/Include/` **FIRST**. Never copy MT4 headers into MT5 or vice versa.
4. Copy **`.ex4` + `.mq4`** (or **`.ex5` + `.mq5`**) from `Indicators/` into `MQL4/Indicators/` (or `MQL5/Indicators/`).
5. Copy files from `Experts/` into `MQL4/Experts/` (or `MQL5/Experts/`).
6. Copy **`.set`** preset files into `MQL4/Presets/` (or `MQL5/Presets/`).
7. On MT4, copy **`.tpl`** template files into `<MT4 Data Folder>/templates/` (the top-level folder beside `MQL4/`, **not** inside `MQL4/`).
8. In MetaTrader, right-click **Indicators** (and **Expert Advisors**) in the **Navigator** panel (`Ctrl+N`) and click **Refresh** — or restart MetaTrader cleanly.

---

## 3. Enabling `WebRequest` URLs (Required Only for Live Feed EAs)

Only EAs that fetch external HTTP feeds require URL whitelisting (`PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE` and live `LPH_MacroBridge_EA` API mode). Pure indicators never require `WebRequest`.

1. Open **Tools -> Options -> Expert Advisors**.
2. Check **Allow algorithmic trading** (if using an EA dashboard) and **Allow WebRequest for listed URL**.
3. Add required hosts explicitly, for example:
   - `https://api-gcp.binance.com`
   - `https://api.binance.com`
   - `https://data-api.binance.vision`
4. Click **OK** and re-attach the EA to your chart.

---

## 4. Loading `.set` Presets & Recompiling Safely in MetaEditor

- **Loading a `.set` Preset:** Drag the indicator/EA onto your chart -> open the **Inputs** tab -> click **Load** -> select the `.set` preset file (e.g., `auto trendfib_volume gold.set` or `LPH_Institutional_Zones_FX.set`) -> click **OK**.
- **Compiling Source (Only Needed If Modifying Inputs):** Every updated package ships precompiled `.ex4`/`.ex5` binaries. If you edit source, press **F4** in MetaTrader to launch MetaEditor -> open the `.mq4`/`.mq5` file -> press **F7 (Compile)** and confirm `0 errors` in the Errors tab before refreshing Navigator.

---

## 5. Common Setup Mistakes & Quick Fixes

- **"Indicator not showing in Navigator -> Indicators":** Check if the tool is an EA (`OnTick()` — e.g., Gold Retrace, Pain Dashboard, PAXG OrderBook EA) and move it to `MQL4/Experts` or `MQL5/Experts`.
- **"Compile error on `LPH_MacroTechnical_Core.mqh` in MT5":** You have the older MT4 header in `MQL5/Include/`. Replace it with the verified MQL5-safe `LPH_MacroTechnical_Core.mqh` (`36.8 KB`) shipped in our updated MT5 ZIPs.
- **"Empty probabilities / small `n` sample counts":** Scroll left on the chart or open **Tools -> Options -> Charts** and increase *Max bars in chart*, then ensure target symbols are visible in **Market Watch (`Ctrl+M`)** for multi-pair scanners.
- **"PAXG Dashboard CSV indicator shows waiting":** Switch to `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE` (live Binance API EA) unless an external script writes `Common/Files/paxg_data.csv`.
"""


def _render_tool_markdown(
    spec: ToolCatalogSpec,
    tool_entry: dict[str, Any],
    evidence: dict[str, Any],
) -> str:
    """Render accurate Markdown reference documentation from verified evidence + catalog."""
    lines: list[str] = []
    lines.append(f"# {spec.title}")
    lines.append("")
    lines.append(f"> **{spec.short_role}**")
    lines.append(f"> Version: `{tool_entry.get('version', 'Current')}` | Platform: `{tool_entry.get('platform', '')}` | Archive Size: `{tool_entry.get('fileSize', '')}` | Updated: `{tool_entry.get('updated', '')}`")
    lines.append("")
    lines.append("## Overview & Purpose")
    lines.append("")
    lines.append(spec.beginner_summary)
    lines.append("")
    lines.append(f"- **Target Users:** {spec.target_audience}")
    lines.append(f"- **Primary Markets:** {spec.primary_markets}")
    lines.append(f"- **Recommended Timeframes:** {spec.primary_timeframes}")
    exec_label = (
        "**Active Order Execution Utility / Hedge EA** (Verify in Strategy Tester & Demo before live use)"
        if evidence["places_orders_in_code"]
        else "**Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)"
    )
    lines.append(f"- **Execution Safety Classification:** {exec_label}")
    if evidence.get("install_folders"):
        lines.append(f"- **MetaTrader Install Destinations:** `{', '.join(evidence['install_folders'])}`")
    if evidence.get("requires_webrequest_urls"):
        urls = ", ".join(f"`{u}`" for u in evidence["requires_webrequest_urls"])
        lines.append(f"- **Required WebRequest Whitelist URLs:** {urls}")
    if evidence.get("custom_includes"):
        incs = ", ".join(f"`{i}`" for i in evidence["custom_includes"])
        lines.append(f"- **Required Include Headers (`Include/`):** {incs}")
    if evidence.get("uses_file_common"):
        lines.append("- **Shared Data Cache (`FILE_COMMON`):** Reads/writes Terminal `Common/Files/` CSV bridge files.")
    lines.append("")

    if spec.screenshots:
        lines.append("## Verified Visuals & Chart Examples")
        lines.append("")
        for shot in spec.screenshots:
            rel_from_doc = "../../" + shot.rel_path
            lines.append(f"![{shot.caption}]({rel_from_doc})")
            lines.append(f"*{shot.caption}*")
            lines.append("")

    lines.append("## How It Works")
    lines.append("")
    for b in spec.how_it_works_bullets:
        lines.append(f"- {b}")
    lines.append("")

    lines.append("## Included Modules & Compiled Components")
    lines.append("")
    lines.append("| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |")
    lines.append("| :--- | :--- | :--- | :--- | :---: | :---: |")
    for src in evidence["sources"]:
        comp_mark = f"Yes (`{src['compiled_binary_name']}`)" if src["has_compiled_binary"] else "No / Precompiled Separately"
        lines.append(
            f"| `{src['filename']}` | {src['platform']} | {src['classification']} | "
            f"{src['version']} | {comp_mark} | {len(src['inputs'])} |"
        )
    lines.append("")

    if evidence["platform_parity_notes"]:
        lines.append("## MT4 vs MT5 Parity Notes")
        lines.append("")
        for note in evidence["platform_parity_notes"]:
            lines.append(f"- {note}")
        lines.append("")

    # Show verified key inputs (up to 40 per primary module, grouped cleanly)
    if evidence["sources"]:
        lines.append("## Verified Configuration Settings & Inputs")
        lines.append("")
        shown_sources = evidence["sources"][:4]
        for src in shown_sources:
            if not src["inputs"]:
                continue
            lines.append(f"### `{src['filename']}` ({src['platform']} — {len(src['inputs'])} inputs)")
            lines.append("")
            lines.append("| Section | Input Parameter | Type | Default Value | Source Note |")
            lines.append("| :--- | :--- | :--- | :--- | :--- |")
            for inp in src["inputs"][:30]:
                sec = str(inp["section"]).replace("|", "/")
                comment = str(inp["comment"]).replace("|", "/") or "—"
                default_val = str(inp["default"]).replace("|", "/")
                lines.append(f"| {sec} | `{inp['name']}` | `{inp['type_name']}` | `{default_val}` | {comment} |")
            if len(src["inputs"]) > 30:
                lines.append(f"| ... | *+{len(src['inputs']) - 30} additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |")
            lines.append("")
        if len(evidence["sources"]) > 4:
            lines.append(f"*Full input tables for all {len(evidence['sources'])} modules are stored in `docs/generated/{evidence['tool_id']}.evidence.json`.*")
            lines.append("")

    if evidence["presets"]:
        lines.append("## Included `.set` Presets & Configuration Examples")
        lines.append("")
        for pre in evidence["presets"]:
            sample_kv = ", ".join(f"`{k}={v}`" for k, v in list(pre["values"].items())[:6])
            lines.append(f"- **`{pre['filename']}`** ({pre['param_count']} parameters): {sample_kv or 'Custom visual preset'}")
        lines.append("")

    if evidence["templates"]:
        lines.append("## Included `.tpl` Chart Templates")
        lines.append("")
        for tpl in evidence["templates"]:
            inds = ", ".join(f"`{i}`" for i in tpl["indicators"][:8]) or "Built-in overlays only"
            exps = ", ".join(f"`{e}`" for e in tpl["experts"])
            extra = f" + Expert `{exps}`" if exps else ""
            lines.append(f"- **`{tpl['filename']}`**: {inds}{extra}")
        lines.append("")

    lines.append("## Best Practices & Workflow Tips")
    lines.append("")
    for tip in spec.best_practices_bullets:
        lines.append(f"- {tip}")
    lines.append("")

    lines.append("## Honest Caveats & Risk Reminders")
    lines.append("")
    for warn in spec.warnings_and_honest_notes:
        lines.append(f"- {warn}")
    lines.append("- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.")
    lines.append("")

    return "\n".join(lines)


def generate_all_documentation(repo_root: Path) -> list[dict[str, Any]]:
    """Extract evidence from rebuilt ZIPs and generate all Markdown docs + evidence JSONs."""
    tools_path = repo_root / "tools.json"
    tools_by_id: dict[str, dict[str, Any]] = {t["id"]: t for t in json.loads(tools_path.read_text(encoding="utf-8"))}

    # Ensure universal installation guide exists
    guides_dir = repo_root / "docs" / "guides"
    guides_dir.mkdir(parents=True, exist_ok=True)
    universal_path = guides_dir / "UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md"
    universal_path.write_text(build_universal_install_markdown(), encoding="utf-8")

    evidences: list[dict[str, Any]] = []
    docs_tools_dir = repo_root / "docs" / "tools"
    gen_dir = repo_root / "docs" / "generated"
    docs_tools_dir.mkdir(parents=True, exist_ok=True)
    gen_dir.mkdir(parents=True, exist_ok=True)

    standalone_zips: dict[str, tuple[Path, str]] = {
        "lph-multi-pair-quant-radar": (
            repo_root / "files" / "LPH_MultiPair_Quant_Radar.zip",
            "v3.81",
        ),
    }
    parent_zip_fallback = {
        "lph-manual-tradability-advisor": "lph-analysis-risk-utilities",
    }

    for tool_id, spec in TOOL_SPECS.items():
        if tool_id in tools_by_id:
            entry = dict(tools_by_id[tool_id])
            zpath = _zip_path_from_tool(repo_root, entry)
        elif tool_id in standalone_zips and standalone_zips[tool_id][0].is_file():
            zpath, sver = standalone_zips[tool_id]
            zbytes = zpath.stat().st_size
            entry = {
                "id": tool_id,
                "name": spec.title,
                "version": sver,
                "platform": "MT4 / MT5",
                "category": "standalone-guide",
                "featured": False,
                "fileSize": f"ZIP • {max(1, round(zbytes / 1024))} KB",
                "updated": next(iter(tools_by_id.values())).get("updated", ""),
                "fileUrl": f"https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/{zpath.name}",
            }
        else:
            parent_entry = tools_by_id[parent_zip_fallback[tool_id]]
            zpath = _zip_path_from_tool(repo_root, parent_entry)
            entry = {
                "id": tool_id,
                "name": spec.title,
                "version": "v0.10 / v0.20",
                "platform": "MT4 / MT5",
                "category": "standalone-guide",
                "featured": False,
                "fileSize": parent_entry.get("fileSize", ""),
                "updated": parent_entry.get("updated", ""),
                "fileUrl": parent_entry.get("fileUrl", ""),
            }

        sources, presets, templates, compiled = _collect_zip_artifacts(
            zpath, name_filter=_STANDALONE_FILTERS.get(tool_id)
        )
        if tool_id == "lph-manual-tradability-advisor" and (repo_root / "files" / "LPH_MT5_Indicators.zip").is_file():
            s5, p5, t5, c5 = _collect_zip_artifacts(
                repo_root / "files" / "LPH_MT5_Indicators.zip",
                name_filter=_STANDALONE_FILTERS.get(tool_id),
            )
            sources.update(s5)
            presets.update(p5)
            templates.update(t5)
            compiled.update(c5)
        # Attach extra verified Multi-Pair Quant Radar MT5 sources if extracting from ProbabilitySuite or Scanner
        evidence = extract_tool_evidence(
            tool_entry=entry,
            source_files=sources,
            preset_files=presets,
            template_files=templates,
            compiled_binaries=compiled,
            extra_notes=spec.warnings_and_honest_notes,
        )
        evidence["archive_path"] = str(zpath.relative_to(repo_root)).replace("\\", "/")
        evidence["fileUrl"] = entry.get("fileUrl", "")
        evidence["fileSize"] = entry.get("fileSize", "")
        evidence["updated"] = entry.get("updated", "")
        evidence["screenshots"] = [
            {"path": s.rel_path, "caption": s.caption, "kind": s.kind} for s in spec.screenshots
        ]
        write_evidence_json(evidence, gen_dir / f"{tool_id}.evidence.json")
        (docs_tools_dir / f"{tool_id}.md").write_text(
            _render_tool_markdown(spec, entry, evidence),
            encoding="utf-8",
        )
        evidences.append(evidence)

    return _write_docs_index(repo_root, evidences)


def _write_docs_index(repo_root: Path, evidences: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Write `docs/INDEX.md` from generated tool evidence records."""
    idx_lines = [
        "# Limitless PH Trading Tools Documentation Index",
        "",
        "All technical specifications, verified installation paths, `.set` preset defaults, and safety disclosures below are automatically extracted from compiled `.mq4`/`.mq5` sources inside each release ZIP.",
        "",
        "- [Universal MT4 & MT5 Installation & Troubleshooting Guide](./guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)",
        "",
        "## Tool & Collection Guides",
        "",
        "| ID | Tool Name | Platform | Version | Execution Model | Documentation | Evidence JSON |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for ev in evidences:
        tid = ev["tool_id"]
        exec_type = "Active EA / Hedge" if ev["places_orders_in_code"] else "Non-Trading Analytics"
        idx_lines.append(
            f"| `{tid}` | {ev['name']} | {ev['platform']} | {ev['version']} | {exec_type} | "
            f"[Guide](./tools/{tid}.md) | [`{tid}.evidence.json`](./generated/{tid}.evidence.json) |"
        )
    idx_lines.append("")
    (repo_root / "docs" / "INDEX.md").write_text("\n".join(idx_lines), encoding="utf-8")
    return evidences


def generate_single_tool_documentation(
    repo_root: Path,
    tool_id: str,
    *,
    tool_entry: dict[str, Any] | None = None,
    archive_path: Path | None = None,
    out_evidence_dir: Path | None = None,
    out_docs_dir: Path | None = None,
    update_index: bool = True,
) -> dict[str, Any]:
    """Regenerate evidence JSON and Markdown docs for one product only (staged or production)."""
    if tool_id not in TOOL_SPECS:
        raise KeyError(f"Unknown tool_id: {tool_id}")
    spec = TOOL_SPECS[tool_id]
    if tool_entry is None:
        tools_by_id = {
            t["id"]: t
            for t in json.loads((repo_root / "tools.json").read_text(encoding="utf-8"))
        }
        tool_entry = tools_by_id.get(tool_id)
        if tool_entry is None:
            parent_id = spec.standalone_parent_id
            parent = tools_by_id.get(parent_id or "")
            if parent is None:
                raise KeyError(f"Missing tools.json entry for {tool_id}")
            tool_entry = {
                "id": tool_id,
                "name": spec.title,
                "version": parent.get("version", ""),
                "platform": parent.get("platform", ""),
                "fileUrl": parent.get("fileUrl", ""),
                "fileSize": parent.get("fileSize", ""),
                "updated": parent.get("updated", ""),
            }

    zpath = archive_path or _zip_path_from_tool(repo_root, tool_entry)
    sources, presets, templates, compiled = _collect_zip_artifacts(
        zpath, name_filter=_STANDALONE_FILTERS.get(tool_id)
    )
    if tool_id == "lph-manual-tradability-advisor" and (repo_root / "files" / "LPH_MT5_Indicators.zip").is_file():
        s5, p5, t5, c5 = _collect_zip_artifacts(
            repo_root / "files" / "LPH_MT5_Indicators.zip",
            name_filter=_STANDALONE_FILTERS.get(tool_id),
        )
        sources.update(s5)
        presets.update(p5)
        templates.update(t5)
        compiled.update(c5)

    evidence = extract_tool_evidence(
        tool_entry=tool_entry,
        source_files=sources,
        preset_files=presets,
        template_files=templates,
        compiled_binaries=compiled,
        extra_notes=spec.warnings_and_honest_notes,
    )
    try:
        evidence["archive_path"] = str(zpath.relative_to(repo_root)).replace("\\", "/")
    except ValueError:
        evidence["archive_path"] = str(zpath).replace("\\", "/")
    evidence["fileUrl"] = tool_entry.get("fileUrl", "")
    evidence["fileSize"] = tool_entry.get("fileSize", "")
    evidence["updated"] = tool_entry.get("updated", "")
    evidence["screenshots"] = [
        {"path": s.rel_path, "caption": s.caption, "kind": s.kind} for s in spec.screenshots
    ]

    ev_dir = out_evidence_dir or (repo_root / "docs" / "generated")
    doc_dir = out_docs_dir or (repo_root / "docs" / "tools")
    ev_dir.mkdir(parents=True, exist_ok=True)
    doc_dir.mkdir(parents=True, exist_ok=True)

    write_evidence_json(evidence, ev_dir / f"{tool_id}.evidence.json")
    (doc_dir / f"{tool_id}.md").write_text(
        _render_tool_markdown(spec, tool_entry, evidence),
        encoding="utf-8",
    )

    if update_index:
        ordered: list[dict[str, Any]] = []
        for tid in TOOL_SPECS:
            ev_p = ev_dir / f"{tid}.evidence.json"
            if ev_p.is_file():
                ordered.append(json.loads(ev_p.read_text(encoding="utf-8")))
        _write_docs_index(repo_root, ordered)

    return evidence
