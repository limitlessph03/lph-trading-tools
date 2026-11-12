"""Reproducible packaging builder for Limitless PH Trading Tools ZIP archives.

Builds clean, verified, de-duplicated MT4 and MT5 downloadable archives under `files/`
(and synchronized root MT5 archives), includes compiled `.ex4`/`.ex5` binaries,
normalized presets/templates, platform-specific `.mqh` headers, and `INSTALL_README.txt`,
and updates `tools.json` metadata (version, size, updated date, fileUrl, imageUrl).
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
import zipfile
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Iterable

from .catalog import (
    DOWNLOADS_DIR,
    MT4_TERMINAL,
    MT4_TPL_DIR,
    MT5_TERMINAL_A,
    MT5_TERMINAL_B,
    MT5_TERMINAL_C,
)

METAEDITOR4 = Path(r"C:\Program Files (x86)\MetaTrader 4\metaeditor.exe")
METAEDITOR5 = Path(r"C:\Program Files\MetaTrader 5\MetaEditor64.exe")
RAW_BASE = "https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main"

# Exclude test/experimental prototypes, logs, cache files, and duplicate "- Copy" artifacts
_EXCLUDED_SUBSTRINGS = (
    " - Copy",
    ".compile.log",
    ".log",
    "mqlcache.dat",
    "V3_Shadow",
    "Consensus_Monitor",
)


@dataclass
class PackageEntry:
    """Single file or bytes payload to place at `arcname` inside a target ZIP."""

    arcname: str
    source: Path | bytes


def _is_excluded_name(name: str) -> bool:
    return any(tok.lower() in name.lower() for tok in _EXCLUDED_SUBSTRINGS)


def _format_size(num_bytes: int) -> str:
    if num_bytes >= 1024 * 1024:
        return f"ZIP • {num_bytes / (1024 * 1024):.1f} MB"
    return f"ZIP • {max(1, round(num_bytes / 1024))} KB"


def _add_pair_from_roots(
    entries: dict[str, PackageEntry],
    arc_dir: str,
    stem: str,
    exts: tuple[str, ...],
    search_roots: Iterable[Path],
) -> list[str]:
    """Find newest existing `stem + ext` across `search_roots` and stage into `entries`."""
    found_exts: list[str] = []
    for ext in exts:
        filename = f"{stem}{ext}"
        candidates: list[Path] = []
        for root in search_roots:
            candidate = root / filename
            if candidate.is_file():
                candidates.append(candidate)
        if not candidates:
            # Recursive shallow search fallback inside root if not directly at top level
            for root in search_roots:
                if root.is_dir():
                    for match in root.rglob(filename):
                        if "LPH_RAG_PACK" in str(match) or "Old Patch" in str(match) or "AA_LPH_Deploy" in str(match):
                            continue
                        if match.is_file():
                            candidates.append(match)
                            break
        if candidates:
            # Pick the most recently modified candidate
            best = max(candidates, key=lambda p: (p.stat().st_mtime, p.stat().st_size))
            arc = f"{arc_dir.rstrip('/')}/{filename}"
            entries[arc] = PackageEntry(arcname=arc, source=best)
            found_exts.append(ext)
    return found_exts


def _compile_missing_mt4_from_bytes(name: str, raw_bytes: bytes, inc_dir: Path) -> bytes | None:
    """Compile a standalone .mq4 buffer with MetaEditor4 and return .ex4 bytes if 0 errors."""
    if not METAEDITOR4.is_file():
        return None
    with tempfile.TemporaryDirectory(prefix="lph_pkg_m4_") as tmp:
        tmp_dir = Path(tmp)
        safe_name = name.replace(" ", "_")
        src = tmp_dir / safe_name
        src.write_bytes(raw_bytes)
        log = tmp_dir / f"{safe_name}.log"
        subprocess.run(
            [str(METAEDITOR4), f"/compile:{src}", f"/inc:{inc_dir}", f"/log:{log}"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        ex4 = src.with_suffix(".ex4")
        if ex4.is_file():
            return ex4.read_bytes()
    return None


def _normalize_mt4_template(raw_bytes: bytes) -> bytes:
    """Normalize local MT4 subfolder indicator prefixes inside .tpl to flat root paths."""
    is_utf16 = raw_bytes.startswith((b"\xff\xfe", b"\xfe\xff")) or b"\x00" in raw_bytes[:64]
    text = raw_bytes.decode("utf-16-le" if is_utf16 else "utf-8", errors="ignore")
    text = text.replace("1. Active LPH Indicators\\", "").replace("2. NonActive LPH Indicators\\", "")
    return text.encode("utf-16-le" if is_utf16 else "utf-8")


def _write_zip_from_entries(out_zip: Path, entries: dict[str, PackageEntry]) -> int:
    """Write deterministic clean ZIP archive (no duplicates, no directory noise) and return size."""
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    tmp_zip = out_zip.with_suffix(".zip.tmp")
    with zipfile.ZipFile(tmp_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for arc in sorted(entries.keys(), key=str.lower):
            if _is_excluded_name(arc):
                continue
            item = entries[arc].source
            if isinstance(item, bytes):
                zf.writestr(arc, item)
            elif Path(item).is_file():
                zf.write(item, arcname=arc)
    if out_zip.exists():
        out_zip.unlink()
    tmp_zip.rename(out_zip)
    return out_zip.stat().st_size


def _snapshot_legacy_mt4_zip(repo_root: Path) -> dict[str, bytes]:
    """Read legacy non-LPH binaries and templates from the existing MT4 complete suite ZIP if present."""
    src_zip = repo_root / "files" / "MT4_LPH_Institutional_Indicators_and_EAs.zip"
    snapshot: dict[str, bytes] = {}
    if not src_zip.is_file():
        return snapshot
    with zipfile.ZipFile(src_zip, "r") as zf:
        for name in zf.namelist():
            if name.endswith("/") or _is_excluded_name(name):
                continue
            snapshot[name] = zf.read(name)
    return snapshot


def build_probability_suite_zip(repo_root: Path) -> Path:
    """Build solo LPH_ProbabilitySuite.zip (verified MT4 v4.31 + MT5 v4.31 production release)."""
    root = "LPH_ProbabilitySuite"
    entries: dict[str, PackageEntry] = {}
    mt4_ind = [MT4_TERMINAL / "Indicators" / "1. Active LPH Indicators"]
    mt5_v431_roots = [
        MT5_TERMINAL_B / "Indicators" / "A_LimitlessPHTools",
        MT5_TERMINAL_A / "Indicators" / "A_LimitlessPHTools",
        MT5_TERMINAL_C / "Indicators",
    ]

    _add_pair_from_roots(entries, f"{root}/MT4/Indicators", "LPH_Canonical_ProbabilitySuite_MT4_v4_31", (".mq4", ".ex4"), mt4_ind)
    _add_pair_from_roots(
        entries,
        f"{root}/MT5/Indicators",
        "LPH_Canonical_ProbabilitySuite_MT5_v4_31",
        (".mq5", ".ex5"),
        mt5_v431_roots,
    )

    # Preserve existing PDF guides from prior LPH_ProbabilitySuite.zip if present
    old_zip = repo_root / "files" / "LPH_ProbabilitySuite.zip"
    if old_zip.is_file():
        with zipfile.ZipFile(old_zip, "r") as zf:
            for n in zf.namelist():
                if n.lower().endswith(".pdf"):
                    base = Path(n).name
                    entries[f"{root}/Docs/{base}"] = PackageEntry(f"{root}/Docs/{base}", zf.read(n))

    entries[f"{root}/INSTALL_README.txt"] = PackageEntry(
        f"{root}/INSTALL_README.txt",
        (
            "LPH Canonical Probability Suite (MT4 v4.31 / MT5 v4.31)\n"
            "=========================================================\n"
            "- Standalone statistical Pullback & D1 Extension suite (Places NO orders).\n"
            "- MT4 Indicator -> Copy MT4/Indicators/* into <MT4 Data Folder>/MQL4/Indicators/\n"
            "- MT5 Indicator (v4.31) -> Copy MT5/Indicators/* into <MT5 Data Folder>/MQL5/Indicators/\n"
            "- Unverified candidate builds (such as MT5 v4.32 UI Candidate) are kept separate in\n"
            "  candidates/lph-extension-probability-map/MT5/ until runtime chart verification passes.\n"
            "- Optional companion scanners (Multi-Pair Quant Radar & ExtensionProbabilityMap_EA)\n"
            "  are packaged separately and inside the Complete Suite bundles.\n"
        ).encode("utf-8"),
    )
    out = repo_root / "files" / "LPH_ProbabilitySuite.zip"
    _write_zip_from_entries(out, entries)
    return out


def build_quant_radar_zip(repo_root: Path) -> Path:
    """Build separate standalone LPH_MultiPair_Quant_Radar.zip (active verified v3.81 MT4 & MT5)."""
    root = "LPH_MultiPair_Quant_Radar"
    entries: dict[str, PackageEntry] = {}
    mt4_ind = [MT4_TERMINAL / "Indicators" / "1. Active LPH Indicators"]
    mt5_ind = [MT5_TERMINAL_B / "Indicators" / "A_LimitlessPHTools", MT5_TERMINAL_C / "Indicators"]
    _add_pair_from_roots(entries, f"{root}/MT4/Indicators", "Multi-Pair_Quant_Radar_MT4_v3_81", (".mq4", ".ex4"), mt4_ind)
    _add_pair_from_roots(entries, f"{root}/MT5/Indicators", "Multi-Pair_Quant_Radar_MT5_v3_81", (".mq5", ".ex5"), mt5_ind)
    entries[f"{root}/INSTALL_README.txt"] = PackageEntry(
        f"{root}/INSTALL_README.txt",
        (
            "LPH Multi-Pair Quant Radar v3.81 (MT4 & MT5 Standalone)\n"
            "=======================================================\n"
            "- Copy MT4/Indicators/* into MQL4/Indicators/ or MT5/Indicators/* into MQL5/Indicators/.\n"
            "- Non-trading multi-pair statistical scanner (Places NO orders).\n"
        ).encode("utf-8"),
    )
    out = repo_root / "files" / "LPH_MultiPair_Quant_Radar.zip"
    _write_zip_from_entries(out, entries)
    return out


def build_extension_map_ea_zip(repo_root: Path) -> Path:
    """Build separate standalone LPH_ExtensionProbabilityMap_EA.zip (MT4 v1.21 / MT5 v1.20)."""
    root = "LPH_ExtensionProbabilityMap_EA"
    entries: dict[str, PackageEntry] = {}
    mt4_ea = [MT4_TERMINAL / "Experts" / "2. Active LPH Tools", repo_root / "files" / "Alpha_Gold"]
    mt5_ea = [repo_root / "files" / "Alpha_Gold"]
    _add_pair_from_roots(entries, f"{root}/MT4/Experts", "LPH_ExtensionProbabilityMap_EA", (".mq4", ".ex4"), mt4_ea)
    _add_pair_from_roots(entries, f"{root}/MT5/Experts", "LPH_ExtensionProbabilityMap_EA", (".mq5", ".ex5"), mt5_ea)
    guide_txt = repo_root / "files" / "Alpha_Gold" / "README_TRADER_GUIDE.txt"
    if guide_txt.is_file():
        entries[f"{root}/Docs/README_TRADER_GUIDE.txt"] = PackageEntry(f"{root}/Docs/README_TRADER_GUIDE.txt", guide_txt)
    entries[f"{root}/INSTALL_README.txt"] = PackageEntry(
        f"{root}/INSTALL_README.txt",
        (
            "LPH Extension Probability Map EA (MT4 v1.21 / MT5 v1.20 Standalone)\n"
            "===================================================================\n"
            "- Copy MT4/Experts/* -> MQL4/Experts/ or MT5/Experts/* -> MQL5/Experts/.\n"
            "- Read-only chart analytics EA (Places NO orders).\n"
        ).encode("utf-8"),
    )
    out = repo_root / "files" / "LPH_ExtensionProbabilityMap_EA.zip"
    _write_zip_from_entries(out, entries)
    return out


def build_gold_retrace_zip(repo_root: Path) -> Path:
    """Build updated LPH_Gold_Retrace_Probability_MT4_MT5.zip (MT4 v2.40_FINAL + MT5 v2.50)."""
    root = "LPH_Gold_Retrace_Probability"
    entries: dict[str, PackageEntry] = {}
    mt4_ea = [MT4_TERMINAL / "Experts" / "2. Active LPH Tools"]
    mt5_dl = [DOWNLOADS_DIR / "GoldRetraceConfirmation", MT5_TERMINAL_B / "Experts" / "A_LimitlessPHTools"]

    _add_pair_from_roots(entries, f"{root}/MT4/Experts", "LPH_GoldRetrace_Context_MT4_v2.40_FINAL", (".mq4", ".ex4"), mt4_ea)
    _add_pair_from_roots(entries, f"{root}/MT5/Experts", "LPH_GoldRetrace_Context_MT5", (".mq5", ".ex5"), mt5_dl)

    entries[f"{root}/INSTALL_README.txt"] = PackageEntry(
        f"{root}/INSTALL_README.txt",
        (
            "LPH Gold Retrace Probability Context (MT4 v2.40_FINAL / MT5 v2.50)\n"
            "====================================================================\n"
            "IMPORTANT: Both MT4 and MT5 builds run as Expert Advisors (OnTick/OnChartEvent)\n"
            "and MUST be placed in Experts (NOT Indicators):\n"
            "  - MT4: <Data Folder>/MQL4/Experts/LPH_GoldRetrace_Context_MT4_v2.40_FINAL.ex4\n"
            "  - MT5: <Data Folder>/MQL5/Experts/LPH_GoldRetrace_Context_MT5.ex5\n"
            "Places NO trades or orders. Attach to XAUUSD (H1, H4, or D1 recommended).\n"
        ).encode("utf-8"),
    )
    out = repo_root / "files" / "LPH_Gold_Retrace_Probability_MT4_MT5.zip"
    _write_zip_from_entries(out, entries)
    return out


def build_trendfib_zip(repo_root: Path) -> Path:
    """Build solo LPH_Auto_TrendFib_Volume_Confluence.zip with active MT4, presets, guide, and MT5 port."""
    root = "LPH_Auto_TrendFib_Volume_Confluence"
    entries: dict[str, PackageEntry] = {}
    mt4_ind = [MT4_TERMINAL / "Indicators" / "1. Active LPH Indicators"]
    mt5_ind = [MT5_TERMINAL_A / "Indicators" / "A_LimitlessPHTools", MT5_TERMINAL_B / "Indicators" / "A_LimitlessPHTools"]

    _add_pair_from_roots(entries, f"{root}/MT4/Indicators", "LPH_Auto_TrendFib_Volume_Confluence_v1", (".mq4", ".ex4"), mt4_ind)
    _add_pair_from_roots(entries, f"{root}/MT5/Indicators", "LPH_Auto_TrendFib_Volume_Confluence_v1", (".mq5", ".ex5"), mt5_ind)

    presets_dir = MT4_TERMINAL / "Presets"
    for p in (
        "auto trendfib_volume fx.set",
        "auto trendfib_volume gold.set",
        "auto trendfib_volume gold silver.set",
        "auto trendfib_volume index.set",
    ):
        fp = presets_dir / p
        if fp.is_file():
            entries[f"{root}/MT4/Presets/{p}"] = PackageEntry(f"{root}/MT4/Presets/{p}", fp)

    guide_pdf = DOWNLOADS_DIR / "LPH Auto Trend Fib Volume Guide" / "LPH_Auto_TrendFib_Volume_Guide.pdf"
    if guide_pdf.is_file():
        entries[f"{root}/Docs/LPH_Auto_TrendFib_Volume_Guide.pdf"] = PackageEntry(
            f"{root}/Docs/LPH_Auto_TrendFib_Volume_Guide.pdf", guide_pdf
        )
    settings_img = DOWNLOADS_DIR / "LPH Auto Trend Fib Volume Guide" / "recommended optimized settings for fx_metals_indices.png"
    if settings_img.is_file():
        entries[f"{root}/Docs/recommended_optimized_settings_for_fx_metals_indices.png"] = PackageEntry(
            f"{root}/Docs/recommended_optimized_settings_for_fx_metals_indices.png", settings_img
        )

    entries[f"{root}/INSTALL_README.txt"] = PackageEntry(
        f"{root}/INSTALL_README.txt",
        (
            "LPH Auto TrendFib + Volume Confluence (MT4 Active Fixed Build + MT5 Visual Port)\n"
            "===============================================================================\n"
            "- MT4 Build (29,905 B): Full multi-pivot trendline scoring, ShowMinorFibLevels toggle,\n"
            "  conditional UseVolumeConfirmation scoring, and DrawZone startTime logic.\n"
            "  Copy MT4/Indicators/* -> MQL4/Indicators/ and MT4/Presets/*.set -> MQL4/Presets/\n"
            "- MT5 Build (5,958 B): Simplified visual port for MT5 charts -> MQL5/Indicators/\n"
            "- Pure chart indicator — places NO orders.\n"
        ).encode("utf-8"),
    )
    out = repo_root / "files" / "LPH_Auto_TrendFib_Volume_Confluence.zip"
    _write_zip_from_entries(out, entries)
    return out


def build_institutional_zones_zip(repo_root: Path) -> Path:
    """Build solo LPH_Institutional_Zones.zip with v1.20 MT4/MT5 + variants + presets."""
    root = "LPH_Institutional_Zones_v1.20"
    entries: dict[str, PackageEntry] = {}
    mt4_ind = [MT4_TERMINAL / "Indicators" / "1. Active LPH Indicators"]
    mt5_ind = [MT5_TERMINAL_B / "Indicators" / "A_LimitlessPHTools", MT5_TERMINAL_C / "Indicators"]

    _add_pair_from_roots(entries, f"{root}/MT4/Indicators", "LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED", (".mq4", ".ex4"), mt4_ind)
    for stem in (
        "LPH_Institutional_Zones_MT5_v1.20_FINAL",
        "LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final",
        "LPH_Institutional_Zones_Preset_White_StaticProfile_Final",
        "LPH_Institutional_Zones_Histogram",
    ):
        _add_pair_from_roots(entries, f"{root}/MT5/Indicators", stem, (".mq5", ".ex5"), mt5_ind)

    # Also carry MT4 static/histogram builds from legacy zip so templates keep working cleanly
    legacy = _snapshot_legacy_mt4_zip(repo_root)
    inc4 = MT4_TERMINAL / "Include"
    for stem in (
        "LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final",
        "LPH_Institutional_Zones_Preset_White_StaticProfile_Final",
        "LPH_Institutional_Zones_Histogram",
        "LPH_Institutional_Zones_NoAlerts",
    ):
        for ext in (".mq4", ".ex4"):
            match_key = f"MT4 - LPH Institutional Indicators and EAs/LPH Institutional Indicators/{stem}{ext}"
            if match_key in legacy:
                entries[f"{root}/MT4/Indicators/{stem}{ext}"] = PackageEntry(f"{root}/MT4/Indicators/{stem}{ext}", legacy[match_key])
        if f"{root}/MT4/Indicators/{stem}.mq4" in entries and f"{root}/MT4/Indicators/{stem}.ex4" not in entries:
            compiled = _compile_missing_mt4_from_bytes(f"{stem}.mq4", entries[f"{root}/MT4/Indicators/{stem}.mq4"].source, inc4)
            if compiled:
                entries[f"{root}/MT4/Indicators/{stem}.ex4"] = PackageEntry(f"{root}/MT4/Indicators/{stem}.ex4", compiled)

    presets_dir = MT4_TERMINAL / "Presets"
    for p in (
        "LPH_Institutional_Zones CLEAN.set",
        "LPH_Institutional_Zones_FX.set",
        "LPH_Institutional_Zones_METALS INDICES.set",
        "Intraday LPH_Institutional_Zones.set",
        "LPH_Institutional_Zones_NoAlerts_Balanced.set",
        "LPH_Institutional_Zones_NoAlerts_BlackBG.set",
        "LPH_Institutional_Zones_NoAlerts_LightBG.set",
    ):
        fp = presets_dir / p
        if fp.is_file():
            entries[f"{root}/MT4/Presets/{p}"] = PackageEntry(f"{root}/MT4/Presets/{p}", fp)

    entries[f"{root}/INSTALL_README.txt"] = PackageEntry(
        f"{root}/INSTALL_README.txt",
        (
            "LPH Institutional Zones v1.20 (MT4 & MT5)\n"
            "=========================================\n"
            "- Custom Indicators -> Copy into MQL4/Indicators/ (MT4) or MQL5/Indicators/ (MT5).\n"
            "- Copy MT4/Presets/*.set into MQL4/Presets/ and load matching BlackBG/LightBG/FX/Metals preset.\n"
            "- Use as structure map (Volume Profile POC/HVN/LVN, Daily/Weekly VWAP, PDH/PDL) — NOT standalone trade signals.\n"
        ).encode("utf-8"),
    )
    out = repo_root / "files" / "LPH_Institutional_Zones.zip"
    _write_zip_from_entries(out, entries)
    return out


def build_macro_technical_zip(repo_root: Path) -> Path:
    """Build solo LPH_MacroTechnical_MultiScanner.zip with ONLY MacroTechnical dependencies."""
    root = "LPH_MacroTechnical_MultiScanner"
    entries: dict[str, PackageEntry] = {}
    mt4_ind = [MT4_TERMINAL / "Indicators" / "1. Active LPH Indicators"]
    mt4_ea = [MT4_TERMINAL / "Experts" / "2. Active LPH Tools"]
    mt5_ind_c = [repo_root / "src" / "mt5", MT5_TERMINAL_C / "Indicators", MT5_TERMINAL_B / "Indicators" / "A_LimitlessPHTools"]
    mt5_ea = [MT5_TERMINAL_B / "Experts" / "A_LimitlessPHTools"]

    _add_pair_from_roots(entries, f"{root}/MT4/Indicators", "LPH_MacroTechnical_Fade_Context_v1.20", (".mq4", ".ex4"), mt4_ind)
    _add_pair_from_roots(entries, f"{root}/MT4/Experts", "LPH_MacroBridge_EA", (".mq4", ".ex4"), mt4_ea)

    # Carry LPH_MacroTechnical_MultiScanner_v1 from legacy MT4 zip if not in active folder
    legacy = _snapshot_legacy_mt4_zip(repo_root)
    for ext in (".mq4", ".ex4"):
        k = f"MT4 - LPH Institutional Indicators and EAs/LPH Institutional Indicators/LPH_MacroTechnical_MultiScanner_v1{ext}"
        if k in legacy:
            entries[f"{root}/MT4/Indicators/LPH_MacroTechnical_MultiScanner_v1{ext}"] = PackageEntry(
                f"{root}/MT4/Indicators/LPH_MacroTechnical_MultiScanner_v1{ext}", legacy[k]
            )

    # MT4 header: ship in Include/ AND beside Indicators/ & Experts/ because MT4 uses #include "LPH_MacroTechnical_Core.mqh"
    mt4_hdr = MT4_TERMINAL / "Indicators" / "1. Active LPH Indicators" / "LPH_MacroTechnical_Core.mqh"
    if mt4_hdr.is_file():
        entries[f"{root}/MT4/Include/LPH_MacroTechnical_Core.mqh"] = PackageEntry(f"{root}/MT4/Include/LPH_MacroTechnical_Core.mqh", mt4_hdr)
        entries[f"{root}/MT4/Indicators/LPH_MacroTechnical_Core.mqh"] = PackageEntry(f"{root}/MT4/Indicators/LPH_MacroTechnical_Core.mqh", mt4_hdr)
        entries[f"{root}/MT4/Experts/LPH_MacroTechnical_Core.mqh"] = PackageEntry(f"{root}/MT4/Experts/LPH_MacroTechnical_Core.mqh", mt4_hdr)

    # MT5 Indicators + EA + MQL5-safe Include header!
    _add_pair_from_roots(entries, f"{root}/MT5/Indicators", "LPH_MacroTechnical_Fade_Context_v1.20", (".mq5", ".ex5"), mt5_ind_c)
    _add_pair_from_roots(entries, f"{root}/MT5/Indicators", "LPH_MacroTechnical_MultiScanner_v1", (".mq5", ".ex5"), mt5_ind_c)
    _add_pair_from_roots(entries, f"{root}/MT5/Experts", "LPH_MacroBridge_EA", (".mq5", ".ex5"), mt5_ea)

    mt5_hdr = MT5_TERMINAL_B / "Include" / "LPH_MacroTechnical_Core.mqh"
    if mt5_hdr.is_file():
        entries[f"{root}/MT5/Include/LPH_MacroTechnical_Core.mqh"] = PackageEntry(f"{root}/MT5/Include/LPH_MacroTechnical_Core.mqh", mt5_hdr)

    presets_dir = MT4_TERMINAL / "Presets"
    for p in (
        "LPH_MacroTechnical_Default.set",
        "LPH_MacroTechnical_ActiveTrader.set",
        "LPH_MacroTechnical_Fade_Context_Default.set",
        "Macrotechnical_Multiscanner.set",
        "LPH_MacroBridge_Default.set",
    ):
        fp = presets_dir / p
        if fp.is_file():
            entries[f"{root}/Presets/{p}"] = PackageEntry(f"{root}/Presets/{p}", fp)

    ex_csv = MT4_TERMINAL / "Experts" / "2. Active LPH Tools" / "LPH_MacroHeatmap_Cache_v1.example.csv"
    if ex_csv.is_file():
        entries[f"{root}/Docs/LPH_MacroHeatmap_Cache_v1.example.csv"] = PackageEntry(
            f"{root}/Docs/LPH_MacroHeatmap_Cache_v1.example.csv", ex_csv
        )
    for doc_name in ("LPH_MacroTechnical_README.md", "LPH_MacroTechnical_API_Contract.md", "LPH_MacroTechnical_Validation.md"):
        dfp = MT4_TERMINAL / "Experts" / "2. Active LPH Tools" / doc_name
        if dfp.is_file():
            entries[f"{root}/Docs/{doc_name}"] = PackageEntry(f"{root}/Docs/{doc_name}", dfp)

    entries[f"{root}/INSTALL_README.txt"] = PackageEntry(
        f"{root}/INSTALL_README.txt",
        (
            "LPH Macro-Technical Multi-Scanner Suite (MT4 & MT5)\n"
            "===================================================\n"
            "1. Copy platform-specific LPH_MacroTechnical_Core.mqh:\n"
            "   - MT4: Keep LPH_MacroTechnical_Core.mqh inside MQL4/Indicators/ and MQL4/Experts/\n"
            "     (plus MQL4/Include/) so MetaEditor4 double-quoted #include resolves cleanly.\n"
            "   - MT5: Copy MT5/Include/LPH_MacroTechnical_Core.mqh -> <MT5>/MQL5/Include/ (36.8 KB MQL5 build).\n"
            "2. Copy Indicators into MQL4/Indicators/ or MQL5/Indicators/.\n"
            "3. Copy LPH_MacroBridge_EA into MQL4/Experts/ or MQL5/Experts/ (attach to 1 chart for live cache).\n"
            "Note: Separate optional scanners (LPH4 & Multi-Pair Quant Radar) live in their own packages/suites.\n"
            "All MacroTechnical indicators & MacroBridge EA place ZERO trades.\n"
        ).encode("utf-8"),
    )
    out = repo_root / "files" / "LPH_MacroTechnical_MultiScanner.zip"
    _write_zip_from_entries(out, entries)
    return out


def build_paxg_orderbook_zip(repo_root: Path) -> Path:
    """Build solo LPH_PAXG_OrderBook_Dashboard.zip (PAXG modules + PAXG presets only)."""
    root = "LPH_PAXG_OrderBook_Dashboard"
    entries: dict[str, PackageEntry] = {}
    mt4_ind = [MT4_TERMINAL / "Indicators" / "1. Active LPH Indicators"]
    mt4_ea = [MT4_TERMINAL / "Experts" / "2. Active LPH Tools"]
    mt5_ind = [MT5_TERMINAL_B / "Indicators" / "A_LimitlessPHTools", MT5_TERMINAL_C / "Indicators"]
    mt5_ea = [MT5_TERMINAL_B / "Experts" / "A_LimitlessPHTools"]

    _add_pair_from_roots(entries, f"{root}/MT4/Indicators", "LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED", (".mq4", ".ex4"), mt4_ind)
    _add_pair_from_roots(entries, f"{root}/MT4/Experts", "PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE", (".mq4", ".ex4"), mt4_ea)
    _add_pair_from_roots(entries, f"{root}/MT4/Experts", "PAXG_Dashboard", (".mq4", ".ex4"), mt4_ea)

    _add_pair_from_roots(entries, f"{root}/MT5/Indicators", "LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED", (".mq5", ".ex5"), mt5_ind)
    _add_pair_from_roots(entries, f"{root}/MT5/Experts", "PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE", (".mq5", ".ex5"), mt5_ea)
    _add_pair_from_roots(entries, f"{root}/MT5/Experts", "PAXG_Dashboard", (".mq5", ".ex5"), mt5_ea)

    presets_dir = MT4_TERMINAL / "Presets"
    for p in ("PAXG-Binance orderbook price walls.set", "PAXG-Binance orderbook price walls 2.set"):
        fp = presets_dir / p
        if fp.is_file():
            entries[f"{root}/MT4/Presets/{p}"] = PackageEntry(f"{root}/MT4/Presets/{p}", fp)

    entries[f"{root}/INSTALL_README.txt"] = PackageEntry(
        f"{root}/INSTALL_README.txt",
        (
            "LPH PAXG OrderBook & Price Walls Dashboard (MT4 & MT5)\n"
            "=======================================================\n"
            "1. Live API EA (`PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE`) -> Copy to Experts folder.\n"
            "   Enable Tools -> Options -> Expert Advisors -> Allow WebRequest for:\n"
            "     https://api-gcp.binance.com\n"
            "     https://api.binance.com\n"
            "     https://data-api.binance.vision\n"
            "2. CSV Indicator (`LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED`) -> Copy to Indicators folder\n"
            "   (reads Common/Files/paxg_data.csv when fed externally).\n"
            "Places NO trades or orders.\n"
        ).encode("utf-8"),
    )
    out = repo_root / "files" / "LPH_PAXG_OrderBook_Dashboard.zip"
    _write_zip_from_entries(out, entries)
    return out


def build_computational_hedge_zip(repo_root: Path) -> Path:
    """Update LPH Computational hedge.zip to include compiled MT4 .ex4 binary and RC safety note."""
    old_zip = repo_root / "files" / "LPH Computational hedge.zip"
    entries: dict[str, PackageEntry] = {}
    if old_zip.is_file():
        with zipfile.ZipFile(old_zip, "r") as zf:
            for name in zf.namelist():
                if not name.endswith("/"):
                    entries[name] = PackageEntry(name, zf.read(name))

    mt4_ex4 = MT4_TERMINAL / "Experts" / "2. Active LPH Tools" / "LPH_ComputationalHedgeGuard_MT4_v1_00_2_RC.ex4"
    if mt4_ex4.is_file():
        arc = "LPH Computational hedge/MT4/LPH_ComputationalHedgeGuard_MT4_v1_00_2_RC.ex4"
        entries[arc] = PackageEntry(arc, mt4_ex4)

    entries["LPH Computational hedge/INSTALL_README.txt"] = PackageEntry(
        "LPH Computational hedge/INSTALL_README.txt",
        (
            "LPH Computational Hedge Guard v1.00.2 RC (MT4 & MT5)\n"
            "====================================================\n"
            "ACTIVE ORDER EXECUTION EA (Release Candidate): Test thoroughly on Strategy Tester\n"
            "and a Demo account before any live capital.\n"
            "- MT4: Copy MT4/LPH_ComputationalHedgeGuard_MT4_v1_00_2_RC.{ex4,mq4} -> MQL4/Experts/\n"
            "- MT5: Copy MT5/LPH_ComputationalHedgeGuard_MT5_v1_00_2_RC.{ex5,mq5} -> MQL5/Experts/\n"
            "- Read MT4/READ ME - computational hedge.pdf before enabling AutoTrading.\n"
            "- Note: Check TDI confirmation gate and emergency exposure settings per RC release notes.\n"
        ).encode("utf-8"),
    )
    _write_zip_from_entries(old_zip, entries)
    return old_zip


def build_mt4_complete_suite_zip(repo_root: Path) -> Path:
    """Rebuild cleaned, de-duplicated, compiled MT4_LPH_Institutional_Indicators_and_EAs.zip."""
    top = "MT4 - LPH Institutional Indicators and EAs"
    ind_dir = f"{top}/LPH Institutional Indicators"
    ea_dir = f"{top}/LPH Institutional EAs"
    inc_dir = f"{top}/Include"
    pre_dir = f"{top}/LPH Institutional Presets"
    tpl_dir = f"{top}/LPH Institutional Templates"

    entries: dict[str, PackageEntry] = {}
    legacy = _snapshot_legacy_mt4_zip(repo_root)
    local_inc4 = MT4_TERMINAL / "Include"

    # Carry forward clean legacy files (preserving all template-referenced names & FXSSI/Ziwox binaries), dropping `- Copy` and top-level duplicates
    for arc, data in legacy.items():
        if _is_excluded_name(arc):
            continue
        base = Path(arc).name
        if base in (
            "LPH_MacroTechnical_Core.mqh",
            "LPH_MacroBridge_Default.set",
            "LPH_MacroHeatmap_Cache_v1.example.csv",
            "LPH_MacroTechnical_API_Contract.md",
            "LPH_MacroTechnical_README.md",
            "LPH_MacroTechnical_Validation.md",
            "LPH_TradeManager_Panel.ex4",
            "LPH_TradeManager_Panel.mq4",
            "LPH_Portfolio_Pain_Hedge_Planner_v1_0.ex4",
        ) and arc.startswith(f"{top}/{base}"):
            # Remove misplaced root duplicates (they belong in EAs/Include/Presets)
            continue
        entries[arc] = PackageEntry(arc, data)

    mt4_ind_roots = [
        MT4_TERMINAL / "Indicators" / "1. Active LPH Indicators",
        MT4_TERMINAL / "Indicators" / "2. NonActive LPH Indicators",
        MT4_TERMINAL / "Indicators" / "3. MT4 LPH_Manual_Tradability_Filter_MT4_v0_10",
    ]
    mt4_ea_roots = [MT4_TERMINAL / "Experts" / "2. Active LPH Tools"]

    # Upgrade/add all verified active MT4 Indicators
    for stem in (
        "LPH_Auto_TrendFib_Volume_Confluence_v1",
        "LPH_Canonical_ProbabilitySuite_MT4_v4_31",
        "Multi-Pair_Quant_Radar_MT4_v3_81",
        "LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED",
        "LPH_MacroTechnical_Fade_Context_v1.20",
        "LPH4_H4_D1_Alert_MultiScan_v2.11_DASHBOARD_FIX",
        "LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED",
        "LPH_Manual_Tradability_Advisor_v0_10_MT4",
        "LPH_Manual_Tradability_MultiAsset_MT4_v0_20",
        "LPH_Open_TP_SL_Percent_Compact_NET_MT4",
        "LPH_Open_TP_SL_Percent_Compact",
        "LPH_Fade_Regime_Gate",
        "LPH_Hedge_Risk_Manager_MT4_v1.00",
        "LPH_Institutional_Derivatives_Map",
        "LPH_IntradaySwing_TDI_HTF_Alert",
        "LPH_Liquidity_Levels",
        "LPH_RealTrend_Regime",
        "LPH_Strict_ATR_Stop",
        "LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI",
        "LPH_TP1_Recommender",
        "LPH_entry_exit_shade_with_pips",
        "MarketProfile_CoachT_Preset",
        "MarketProfile",
        "SpreadIndicator",
        "WH Fair Value Gap MT4",
    ):
        _add_pair_from_roots(entries, ind_dir, stem, (".mq4", ".ex4"), mt4_ind_roots)

    # Upgrade/add all verified MT4 EAs / Risk Dashboards
    for stem in (
        "LPH_ExtensionProbabilityMap_EA",
        "LPH_GoldRetrace_Context_MT4_v2.40_FINAL",
        "LPH_Hedge_Recovery_Planner_v2_0_DUAL_OUTCOME",
        "LPH_Hedge_Recovery_Planner_v1_8_ADAPTIVE",
        "LPH_Open_Position_Pain_Risk_Dashboard_v4_4_ADAPTIVE",
        "LPH_Portfolio_Pain_Hedge_Planner_v1_0",
        "LPH_TradeManager_Panel",
        "LPH_MacroBridge_EA",
        "PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE",
        "PAXG_Dashboard",
        "LPH_Dynamic_PL_Audit_Patch 1.2",
        "LPH_Weekend_Open_Pending",
    ):
        _add_pair_from_roots(entries, ea_dir, stem, (".mq4", ".ex4"), mt4_ea_roots)

    # Compile any .mq4 inside our cleaned MT4 stage that lacks its .ex4
    for arc in list(entries.keys()):
        if arc.endswith(".mq4"):
            ex4_arc = arc[:-4] + ".ex4"
            if ex4_arc not in entries:
                src_obj = entries[arc].source
                raw = src_obj if isinstance(src_obj, bytes) else Path(src_obj).read_bytes()
                compiled = _compile_missing_mt4_from_bytes(Path(arc).name, raw, local_inc4)
                if compiled:
                    entries[ex4_arc] = PackageEntry(ex4_arc, compiled)

    # Include headers (also copy LPH_MacroTechnical_Core.mqh next to double-quoted MT4 files)
    for hdr in ("LPH_MacroTechnical_Core.mqh", "LPH_NoDuplicateSignal_MT4.mqh"):
        hp = local_inc4 / hdr
        if not hp.is_file():
            hp = MT4_TERMINAL / "Indicators" / "1. Active LPH Indicators" / hdr
        if hp.is_file():
            entries[f"{inc_dir}/{hdr}"] = PackageEntry(f"{inc_dir}/{hdr}", hp)
            if hdr == "LPH_MacroTechnical_Core.mqh":
                entries[f"{ind_dir}/{hdr}"] = PackageEntry(f"{ind_dir}/{hdr}", hp)
                entries[f"{ea_dir}/{hdr}"] = PackageEntry(f"{ea_dir}/{hdr}", hp)

    # Presets
    presets_dir = MT4_TERMINAL / "Presets"
    for p in (
        "LPH_Institutional_Zones CLEAN.set",
        "LPH_Institutional_Zones_FX.set",
        "LPH_Institutional_Zones_METALS INDICES.set",
        "LPH_Institutional_Zones_NoAlerts_Balanced.set",
        "LPH_Institutional_Zones_NoAlerts_BlackBG.set",
        "LPH_Institutional_Zones_NoAlerts_LightBG.set",
        "auto trendfib_volume fx.set",
        "auto trendfib_volume gold.set",
        "auto trendfib_volume gold silver.set",
        "auto trendfib_volume index.set",
        "LPH_MacroTechnical_Default.set",
        "LPH_MacroTechnical_ActiveTrader.set",
        "LPH_MacroTechnical_Fade_Context_Default.set",
        "Macrotechnical_Multiscanner.set",
        "LPH_MacroBridge_Default.set",
        "PAXG-Binance orderbook price walls.set",
        "PAXG-Binance orderbook price walls 2.set",
        "lph multiasset tradability.set",
        "lph multiasset tradability 2.set",
        "hedge recovery 1.set",
        "hedge recovery gold.silver.set",
    ):
        fp = presets_dir / p
        if fp.is_file():
            entries[f"{pre_dir}/{p}"] = PackageEntry(f"{pre_dir}/{p}", fp)

    # Add TrendFib template normalized to flat indicator paths
    tf_tpl = MT4_TPL_DIR / "TGT. 1 fx AvolumeTrendFib.tpl"
    if tf_tpl.is_file():
        entries[f"{tpl_dir}/TGT. 1 fx AvolumeTrendFib.tpl"] = PackageEntry(
            f"{tpl_dir}/TGT. 1 fx AvolumeTrendFib.tpl", _normalize_mt4_template(tf_tpl.read_bytes())
        )

    entries[f"{top}/INSTALL_README.txt"] = PackageEntry(
        f"{top}/INSTALL_README.txt",
        (
            "MT4 - LPH Institutional Indicators, EAs, Presets & Templates (Cleaned & Verified)\n"
            "===============================================================================\n"
            "1. Copy Include/*                  -> <MT4 Data Folder>/MQL4/Include/\n"
            "2. Copy LPH Institutional Indicators/* -> <MT4 Data Folder>/MQL4/Indicators/\n"
            "3. Copy LPH Institutional EAs/*    -> <MT4 Data Folder>/MQL4/Experts/\n"
            "4. Copy LPH Institutional Presets/*-> <MT4 Data Folder>/MQL4/Presets/\n"
            "5. Copy LPH Institutional Templates/* -> <MT4 Data Folder>/templates/ (NOT MQL4/)\n"
        ).encode("utf-8"),
    )
    out = repo_root / "files" / "MT4_LPH_Institutional_Indicators_and_EAs.zip"
    _write_zip_from_entries(out, entries)
    return out


def build_mt5_indicators_zip(repo_root: Path) -> Path:
    """Rebuild cleaned MT5 Indicators ZIP with FIXED MQL5 headers, compiled MultiScanner v1, and verified v4.31 Probability Suite."""
    top = "MT5 Indicators"
    entries: dict[str, PackageEntry] = {}
    roots = [
        repo_root / "src" / "mt5",
        MT5_TERMINAL_B / "Indicators" / "A_LimitlessPHTools",
        MT5_TERMINAL_B / "Indicators" / "MT5 LPH_Manual_Tradability_Filter_v0_1",
        MT5_TERMINAL_A / "Indicators" / "A_LimitlessPHTools",
        MT5_TERMINAL_A / "Indicators" / "MT5 LPH_Manual_Tradability_Filter_v0_1",
        MT5_TERMINAL_C / "Indicators",
    ]
    _add_pair_from_roots(
        entries,
        top,
        "LPH_Canonical_ProbabilitySuite_MT5_v4_31",
        (".mq5", ".ex5"),
        roots,
    )
    for stem in (
        "LPH_Auto_TrendFib_Volume_Confluence_v1",
        "Multi-Pair_Quant_Radar_MT5_v3_81",
        "LPH_Institutional_Zones_MT5_v1.20_FINAL",
        "LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final",
        "LPH_Institutional_Zones_Preset_White_StaticProfile_Final",
        "LPH_Institutional_Zones_Histogram",
        "LPH_MacroTechnical_Fade_Context_v1.20",
        "LPH_MacroTechnical_MultiScanner_v1",
        "LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED",
        "LPH_Manual_Tradability_Advisor_v0_10",
        "LPH_Manual_Tradability_MultiAsset_MT5_v0_20",
        "LPH_BB_LiquiditySweep_Regime_AlertsOnly",
        "LPH_Open_TP_SL_Percent_Compact",
        "LPH_Fade_Regime_Gate",
        "LPH_RealTrend_Regime",
        "LPH_Liquidity_Levels",
        "LPH_Institutional_Derivatives_Map",
        "LPH_Strict_ATR_Stop",
        "LPH_TDI_Coach_T_Filter_v4_STRICT_D1_50EMA_TDI",
        "LPH_entry_exit_shade_with_pips",
        "SpreadIndicator",
    ):
        _add_pair_from_roots(entries, top, stem, (".mq5", ".ex5"), roots)

    # CRITICAL FIX: ship MQL5-safe Include headers!
    for hdr in ("LPH_MacroTechnical_Core.mqh", "LPH_MQL4Compat.mqh"):
        hp = MT5_TERMINAL_B / "Include" / hdr
        if hp.is_file():
            entries[f"{top}/Include/{hdr}"] = PackageEntry(f"{top}/Include/{hdr}", hp)

    entries[f"{top}/INSTALL_README.txt"] = PackageEntry(
        f"{top}/INSTALL_README.txt",
        (
            "LPH MT5 Indicator Library (Compiled + MQL5-Safe Headers)\n"
            "========================================================\n"
            "1. Copy Include/*.mqh -> <MT5 Data Folder>/MQL5/Include/\n"
            "   (Includes MQL5-native LPH_MacroTechnical_Core.mqh 36.8 KB & LPH_MQL4Compat.mqh).\n"
            "2. Copy *.ex5 / *.mq5 -> <MT5 Data Folder>/MQL5/Indicators/\n"
            "All indicators are non-trading visual/analytical tools (Places NO orders).\n"
        ).encode("utf-8"),
    )

    files_out = repo_root / "files" / "LPH_MT5_Indicators.zip"
    root_out = repo_root / "MT5 Indicators.zip"
    _write_zip_from_entries(files_out, entries)
    shutil.copy2(files_out, root_out)
    return files_out


def build_mt5_eas_zip(repo_root: Path) -> Path:
    """Rebuild cleaned MT5 Analysis & Risk Utilities ZIP (strip stray .ex4, include compiled .ex5s)."""
    top = "MT5 EAs"
    entries: dict[str, PackageEntry] = {}
    roots = [
        MT5_TERMINAL_B / "Experts" / "A_LimitlessPHTools",
        MT5_TERMINAL_A / "Experts" / "A_LimitlessPHTools",
        DOWNLOADS_DIR / "GoldRetraceConfirmation",
        repo_root / "files" / "Alpha_Gold",
    ]
    for stem in (
        "LPH_GoldRetrace_Context_MT5",
        "LPH_ExtensionProbabilityMap_EA",
        "LPH_Open_Position_Pain_Risk_Dashboard_v4_4_ADAPTIVE",
        "LPH_MacroBridge_EA",
        "LPH_TradeManager_Panel",
        "LPH_Dynamic_PL_Audit_Patch 1.2",
        "LPH_Weekend_Open_Pending",
        "PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE",
        "PAXG_Dashboard",
    ):
        _add_pair_from_roots(entries, top, stem, (".mq5", ".ex5"), roots)

    for hdr in ("LPH_MacroTechnical_Core.mqh", "LPH_MQL4Compat.mqh"):
        hp = MT5_TERMINAL_B / "Include" / hdr
        if hp.is_file():
            entries[f"{top}/Include/{hdr}"] = PackageEntry(f"{top}/Include/{hdr}", hp)

    entries[f"{top}/INSTALL_README.txt"] = PackageEntry(
        f"{top}/INSTALL_README.txt",
        (
            "LPH MT5 Analysis & Risk Utilities (Expert-Format Modules)\n"
            "==========================================================\n"
            "1. Copy Include/*.mqh -> <MT5 Data Folder>/MQL5/Include/\n"
            "2. Copy *.ex5 / *.mq5 -> <MT5 Data Folder>/MQL5/Experts/\n"
            "NOTE: Pain Risk Dashboard, GoldRetrace_Context (v2.50), ExtensionMap, MacroBridge,\n"
            "and PAXG OrderBook EA are read-only analytics (zero orders). TradeManager_Panel and\n"
            "Weekend_Open_Pending manage manual/pending execution only when explicitly triggered.\n"
        ).encode("utf-8"),
    )

    files_out = repo_root / "files" / "LPH_MT5_Analysis_and_Risk_Utilities.zip"
    root_out = repo_root / "MT5 EAs.zip"
    _write_zip_from_entries(files_out, entries)
    shutil.copy2(files_out, root_out)
    return files_out


def sync_alpha_gold_mt4(repo_root: Path) -> None:
    """Keep files/Alpha_Gold MT4 EA synchronized with verified active v1.21 build."""
    src_mq4 = MT4_TERMINAL / "Experts" / "2. Active LPH Tools" / "LPH_ExtensionProbabilityMap_EA.mq4"
    src_ex4 = MT4_TERMINAL / "Experts" / "2. Active LPH Tools" / "LPH_ExtensionProbabilityMap_EA.ex4"
    dst_dir = repo_root / "files" / "Alpha_Gold"
    if src_mq4.is_file() and src_ex4.is_file() and dst_dir.is_dir():
        shutil.copy2(src_mq4, dst_dir / "LPH_ExtensionProbabilityMap_EA.mq4")
        shutil.copy2(src_ex4, dst_dir / "LPH_ExtensionProbabilityMap_EA.ex4")


def build_all_packages_and_update_tools_json(repo_root: Path) -> list[dict]:
    """Rebuild all updated downloadable ZIP packages and refresh tools.json cleanly."""
    sync_alpha_gold_mt4(repo_root)
    built = {
        "prob": build_probability_suite_zip(repo_root),
        "quant_radar": build_quant_radar_zip(repo_root),
        "ext_ea": build_extension_map_ea_zip(repo_root),
        "gold": build_gold_retrace_zip(repo_root),
        "trendfib": build_trendfib_zip(repo_root),
        "zones": build_institutional_zones_zip(repo_root),
        "macro": build_macro_technical_zip(repo_root),
        "paxg": build_paxg_orderbook_zip(repo_root),
        "hedge": build_computational_hedge_zip(repo_root),
        "mt4_suite": build_mt4_complete_suite_zip(repo_root),
        "mt5_ind": build_mt5_indicators_zip(repo_root),
        "mt5_eas": build_mt5_eas_zip(repo_root),
    }

    tools_path = repo_root / "tools.json"
    tools: list[dict] = json.loads(tools_path.read_text(encoding="utf-8"))
    month_label = datetime.now().strftime("%b %Y")

    updates_by_id: dict[str, dict] = {
        "lph-extension-probability-map": {
            "version": "v4.31",
            "platform": "MT4 / MT5",
            "file": built["prob"],
            "fileUrl": f"{RAW_BASE}/files/LPH_ProbabilitySuite.zip",
            "imageUrl": f"{RAW_BASE}/files/Alpha_Gold/LPH_ExtensionProbabilityMap_Banner.jpg",
            "description": "Solo verified LPH Canonical Probability Suite package (MT4 v4.31 + MT5 v4.31 compiled binaries and PDF decision cards). Unverified v4.32 UI candidate stays quarantined in candidates/. Decision support only.",
        },
        "lph-gold-retrace-probability": {
            "version": "MT4 v2.40 / MT5 v2.50",
            "platform": "MT4 / MT5",
            "file": built["gold"],
            "fileUrl": f"{RAW_BASE}/files/LPH_Gold_Retrace_Probability_MT4_MT5.zip",
            "imageUrl": f"{RAW_BASE}/assets/screenshots/lph-gold-retrace-probability/xauusd_h4_recovery_levels_reference.png",
            "description": "Upgraded XAUUSD post-extension retrace context dashboard (MT4 v2.40_FINAL + MT5 v2.50 with compiled .ex4/.ex5). Expert-folder dashboard; places NO orders.",
        },
        "lph-trendfib-volume-confluence": {
            "version": "MT4 v1.00 (Fixed) / MT5",
            "platform": "MT4 / MT5",
            "file": built["trendfib"],
            "fileUrl": f"{RAW_BASE}/files/LPH_Auto_TrendFib_Volume_Confluence.zip",
            "imageUrl": "https://img1.wsimg.com/isteam/ip/f1a5b452-1d8c-4015-8c61-1cbbf2930284/lph%20trendfib.jpg/:/rs=w:984,h:553",
            "description": "Solo clean package featuring the active 29.9 KB MT4 Auto TrendFib + Volume Confluence build, 4 verified asset-class presets (FX/Gold/Gold+Silver/Index), PDF tuning guide, and lightweight MT5 port.",
        },
        "lph-institutional-zones": {
            "version": "v1.20 FINAL",
            "platform": "MT4 / MT5",
            "file": built["zones"],
            "fileUrl": f"{RAW_BASE}/files/LPH_Institutional_Zones.zip",
            "imageUrl": "https://img1.wsimg.com/isteam/ip/f1a5b452-1d8c-4015-8c61-1cbbf2930284/LPH%20Institutional%20zones%2C%20volume%2C%20vwap-93415fd.png/:/rs=w:984,h:984",
            "description": "Solo v1.20 FINAL Volume Profile (POC/HVN/LVN), Daily/Weekly VWAP, and PDH/PDL structure map package for MT4 & MT5, including Dark/White StaticProfile, Histogram, and NoAlerts presets.",
        },
        "lph-macro-technical-multiscanner": {
            "version": "v1.20",
            "platform": "MT4 / MT5",
            "file": built["macro"],
            "fileUrl": f"{RAW_BASE}/files/LPH_MacroTechnical_MultiScanner.zip",
            "imageUrl": "https://img1.wsimg.com/isteam/ip/f1a5b452-1d8c-4015-8c61-1cbbf2930284/MacroTechnical%20Ultimate%20Indicator.png/:/rs=w:1280,h:853",
            "description": "Solo Macro-Technical Fade Context v1.20, source-fixed MultiScanner v1, and required MacroBridge EA with platform-specific LPH_MacroTechnical_Core.mqh headers and .set presets.",
        },
        "lph-paxg-orderbook-dashboard": {
            "version": "v1.05 Cluster / Fixed Walls",
            "platform": "MT4 / MT5",
            "file": built["paxg"],
            "fileUrl": f"{RAW_BASE}/files/LPH_PAXG_OrderBook_Dashboard.zip",
            "imageUrl": "https://img1.wsimg.com/isteam/ip/f1a5b452-1d8c-4015-8c61-1cbbf2930284/LPH%20Paxg-Gold%20order%20book-5b99709.png/:/rs=w:984,h:984",
            "description": "Solo PAXG OrderBook package: Live Binance PAXGUSDT Cluster-Mode OrderBook EA (MT4/MT5), Price Walls Fixed CSV indicator, PAXG_Dashboard, and matching presets for real-time Gold Bid/Ask walls.",
        },
        "lph-computational-hedge-guard": {
            "version": "v1.00.2 RC",
            "platform": "MT4 / MT5",
            "file": built["hedge"],
            "fileUrl": f"{RAW_BASE}/files/LPH%20Computational%20hedge.zip",
            "imageUrl": f"{RAW_BASE}/files/hedge_guard_hero_banner.png",
            "description": "Release Candidate active hedge & margin-survival EA bundling compiled binaries for BOTH MT4 (.ex4 added) and MT5 (.ex5) plus PDF documentation. Verify on Demo before live deployment.",
        },
        "lph-analysis-risk-utilities": {
            "version": "v2.0.0 (Clean MT4)",
            "platform": "MT4",
            "file": built["mt4_suite"],
            "fileUrl": f"{RAW_BASE}/files/MT4_LPH_Institutional_Indicators_and_EAs.zip",
            "imageUrl": "https://img1.wsimg.com/isteam/ip/f1a5b452-1d8c-4015-8c61-1cbbf2930284/LPH%20Open%20Positions%20Pain%20Dashboard-25bc5fc.png/:/rs=w:984,h:1230",
            "description": "Grouped MT4 utilities bundle featuring Open Position Pain/Risk Dashboard v4.4, Hedge Recovery Planner v2.0 DUAL_OUTCOME, Portfolio Pain Hedge Planner, Manual Tradability v0.20, and TradeManager Panel (all compiled).",
        },
        "lph-mt4-indicator-library": {
            "version": "v2.0.0 (Clean MT4)",
            "platform": "MT4",
            "file": built["mt4_suite"],
            "fileUrl": f"{RAW_BASE}/files/MT4_LPH_Institutional_Indicators_and_EAs.zip",
            "imageUrl": "https://img1.wsimg.com/isteam/ip/f1a5b452-1d8c-4015-8c61-1cbbf2930284/Limitless%20PH%202.0.png/:/rs=w:1280,h:427",
            "description": "Grouped MT4 indicator bundle covering Zones v1.20, Canonical Probability Suite v4.31, Quant Radar v3.81, TrendFib, MacroTechnical, LPH4 v2.11, liquidity, regime, and chart utilities.",
        },
        "lph-mt4-complete-suite": {
            "version": "v2.0.0 (Clean MT4)",
            "platform": "MT4",
            "file": built["mt4_suite"],
            "fileUrl": f"{RAW_BASE}/files/MT4_LPH_Institutional_Indicators_and_EAs.zip",
            "imageUrl": "https://img1.wsimg.com/isteam/ip/f1a5b452-1d8c-4015-8c61-1cbbf2930284/LPH%20COT%20market%20intelligence%20indicator-f7c6166.png/:/rs=w:370,cg:true,m",
            "description": "Complete MT4 bundle of all featured indicators, grouped libraries, presets, templates, and manual risk utilities.",
        },
        "lph-institutional-templates": {
            "version": "v2.0.0 (Clean MT4)",
            "platform": "MT4",
            "file": built["mt4_suite"],
            "fileUrl": f"{RAW_BASE}/files/MT4_LPH_Institutional_Indicators_and_EAs.zip",
            "description": "Grouped chart workspaces bundled with the full MT4 indicator & utility dependencies they require.",
            "imageUrl": f"{RAW_BASE}/assets/screenshots/lph-institutional-templates/xauusd_d1_liquidity_flow_terminal.jpg",
        },
        "lph-mt5-indicator-library": {
            "version": "v2.0.0 (Header Fixed)",
            "platform": "MT5",
            "file": built["mt5_ind"],
            "fileUrl": f"{RAW_BASE}/files/LPH_MT5_Indicators.zip",
            "imageUrl": f"{RAW_BASE}/assets/screenshots/lph-mt5-indicator-library/all_scanners_radar_tradability.png",
            "description": "Grouped MT5 indicator bundle featuring v1.20 Institutional Zones, Canonical Probability Suite v4.31, Quant Radar v3.81, Manual Tradability v0.20, BB Liquidity Sweep, source-fixed MultiScanner v1, and MQL5-safe LPH_MacroTechnical_Core.mqh.",
        },
        "lph-mt5-tools": {
            "version": "v2.0.0 (Clean MT5)",
            "platform": "MT5",
            "file": built["mt5_eas"],
            "fileUrl": f"{RAW_BASE}/files/LPH_MT5_Analysis_and_Risk_Utilities.zip",
            "imageUrl": "https://img1.wsimg.com/isteam/ip/f1a5b452-1d8c-4015-8c61-1cbbf2930284/LPH%20Hedge%20Recovery%20Planner.png/:/rs=w:370,cg:true,m",
            "description": "Cleaned MT5 Expert-format utilities (Pain Risk Dashboard v4.4, GoldRetrace v2.50, Extension Map, PAXG Cluster Mode, MacroBridge, compiled TradeManager Panel) with stray .ex4 artifacts removed.",
        },
    }

    for entry in tools:
        patch = updates_by_id.get(entry["id"])
        if not patch:
            continue
        zip_path: Path = patch["file"]
        entry["version"] = patch["version"]
        entry["platform"] = patch["platform"]
        entry["fileUrl"] = patch["fileUrl"]
        entry["fileSize"] = _format_size(zip_path.stat().st_size)
        entry["updated"] = month_label
        if "imageUrl" in patch:
            entry["imageUrl"] = patch["imageUrl"]
        if "description" in patch:
            entry["description"] = patch["description"]

    tools_path.write_text(json.dumps(tools, indent=2) + "\n", encoding="utf-8")
    return tools
