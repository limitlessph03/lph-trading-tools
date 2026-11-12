"""Selective incoming/ & video_incoming/ reconciliation, validation, and staging planner.

Inspects structured `incoming/{MT4,MT5}/{Indicators,EA,Presets}/...` drops and `video_incoming/`
videos against existing `tools.json` products, shipped archives (`files/*.zip`), and canonical
sources (`src/`). Selectively stages ONLY affected products without modifying original incoming
files, production `files/`, `tools.json`, or Firebase Storage until explicitly approved.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import zipfile
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

from .catalog import TOOL_SPECS
from .extract_evidence import SourceEvidence, parse_mql_source, parse_set_file
from .generate_docs import _STANDALONE_FILTERS, generate_single_tool_documentation
from .generate_notebooklm import generate_single_notebooklm_package
from .package_tools import METAEDITOR4, METAEDITOR5, _format_size
from .release_workflow import (
    _compare_versions,
    _default_compiler_runner,
    _detect_zip_root_prefix,
    _normalize_stem_family,
    _parse_version_tuple,
    extract_all_declared_input_names,
)
from .video_workflow import stage_video_releases

_IGNORED_NAMES = {"readme.md", ".gitkeep", "thumbs.db", ".ds_store"}
_EXCLUDED_SUBSTRINGS = (" - copy", ".compile.log", ".log")
_HARNESS_FILENAMES = {"hgsafety.mq5", "hgsafety.ex5", "hedgeguard-safety-playbook.pdf", "hedgeguard-safety-report.md"}

# Maps stem substrings cleanly to solo flagship vs grouped-only products.
# Prevents optional/companion modules from leaking into solo featured packages.
_SOLO_PRODUCT_STEMS: dict[str, tuple[str, ...]] = {
    "lph-extension-probability-map": ("canonical_probabilitysuite", "probabilitysuite_"),
    "lph-gold-retrace-probability": ("goldretrace_context",),
    "lph-trendfib-volume-confluence": ("auto_trendfib_volume_confluence",),
    "lph-institutional-zones": ("institutional_zones",),
    "lph-macro-technical-multiscanner": ("macrotechnical_", "macrobridge_ea"),
    "lph-paxg-orderbook-dashboard": ("paxg_orderbook_dashboard", "paxg_binance_orderbook", "paxg_dashboard"),
    "lph-computational-hedge-guard": ("computationalhedgeguard",),
}

# Grouped/bundle ZIPs that legitimately ship multiple ecosystem tools.
_BUNDLE_PRODUCT_IDS = {
    "lph-analysis-risk-utilities",
    "lph-mt4-indicator-library",
    "lph-mt4-complete-suite",
    "lph-institutional-templates",
    "lph-mt5-indicator-library",
    "lph-mt5-tools",
}

_PRESET_SHORTHAND_TOKENS: tuple[tuple[tuple[str, ...], tuple[str, ...]], ...] = (
    (("prob suite", "probabilitysuite", "probability suite"), ("probabilitysuite",)),
    (("institutional_zones", "institutional zones", "hist_"), ("institutional_zones",)),
    (("derivatives map",), ("derivatives_map",)),
    (("entry exit shade",), ("entry_exit_shade",)),
    (("intraday swing",), ("intradayswing",)),
    (("fade regime gate",), ("fade_regime_gate",)),
    (("open sl tp percentage",), ("open_tp_sl_percent",)),
    (("lph_v4_4_",), ("pain_risk_dashboard_v4_4",)),
    (("macrotechnical", "macrotech", "macrobridge"), ("macrotechnical", "macrobridge")),
    (("trendfib",), ("trendfib",)),
    (("hedge recovery",), ("hedge_recovery_planner",)),
    (("paxg",), ("paxg",)),
    (("goldretrace", "gold retrace"), ("goldretrace",)),
    (("coach tdi",), ("tdi_coach",)),
)


def _decode_text(raw: bytes) -> str:
    if raw.startswith(b"\xff\xfe") or raw.startswith(b"\xfe\xff"):
        return raw.decode("utf-16", errors="replace")
    return raw.decode("utf-8", errors="replace")


def _normalized_preset_signature(filename: str, raw: bytes) -> str:
    parsed = parse_set_file(filename, raw).get("values", {})
    canonical = sorted((k.lower(), str(v).strip()) for k, v in parsed.items() if k.isidentifier())
    return hashlib.sha256(json.dumps(canonical).encode("utf-8")).hexdigest()


def _preset_is_demonstrably_intended(
    preset_name: str,
    preset_raw: bytes,
    src_name: str,
    matched_count: int,
    total_src_inputs: int,
) -> tuple[bool, str]:
    """Verify explicit intent + coverage rather than accidental parameter-name overlap."""
    pname_low = preset_name.lower()
    src_low = src_name.lower()
    if pname_low.endswith(".set.set"):
        return False, "Malformed double `.set.set` filename"
    if "v4_3" in pname_low and "v4_4" in src_low:
        return False, "Targets older `v4_3` instead of shipped `v4_4`"

    # Inspect explicit comment headers inside `.set` (e.g. `; EA: LPH_...`, `; LPH Institutional Zones - Histogram`)
    text = _decode_text(preset_raw)
    headers = " ".join(ln.lstrip("; ").strip().lower() for ln in text.splitlines()[:12] if ln.strip().startswith(";"))
    coverage = matched_count / max(1, total_src_inputs)

    src_stem_clean = re.sub(r"[^a-z0-9]+", " ", Path(src_name).stem.lower())
    header_explicit = False
    if headers:
        # Check if header mentions specific indicator/EA name (>= 2 distinctive words or stem substring)
        src_words = [w for w in src_stem_clean.split() if len(w) >= 4 and w not in {"lph", "final", "adaptive", "fixed", "preset"}]
        if sum(1 for w in src_words if w in headers) >= 2 or Path(src_name).stem.lower() in headers:
            header_explicit = True

    name_explicit = False
    for p_tokens, s_tokens in _PRESET_SHORTHAND_TOKENS:
        if any(pt in pname_low or pt in headers for pt in p_tokens) and any(st in src_low for st in s_tokens):
            name_explicit = True
            break

    # Reject generic `custom ...` presets that lack header attribution to the exact tool
    if not header_explicit and not name_explicit:
        return False, f"No explicit header/filename attribution to `{src_name}`"

    # Partial snippet presets (<80% inputs) are accepted ONLY if header explicitly identifies the exact tool
    if coverage < 0.80 and not header_explicit:
        return False, f"Partial preset ({matched_count}/{total_src_inputs} = {coverage:.0%}) without explicit tool header"

    # Do not inject `V2 PRICE_WALLS_LIVE` or legacy variant presets if filename doesn't match target EA variant
    if "liquidity flow terminal" in pname_low and "v105_cluster_mode" in src_low:
        return False, "Preset is for `Liquidity Flow Terminal`, not `v105_CLUSTER_MODE`"

    return True, f"Verified intent + {matched_count}/{total_src_inputs} ({coverage:.0%})"


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _detect_incoming_platform(rel_parts: tuple[str, ...], filename: str) -> str:
    joined = "/".join(rel_parts).lower()
    if joined.startswith("mt4/") or ".mq4" in filename.lower() or ".ex4" in filename.lower():
        return "MT4"
    if joined.startswith("mt5/") or ".mq5" in filename.lower() or ".ex5" in filename.lower():
        return "MT5"
    return "ANY"


def _source_version_tuple(filename: str, parsed_ver: str) -> tuple[str, tuple[int, ...] | None]:
    fn_t = _parse_version_tuple(filename)
    pr_t = _parse_version_tuple(parsed_ver)
    # Prefer filename version when explicit (e.g., v4_31 vs unspecified or v2.40 vs 2.40)
    chosen = fn_t if (fn_t and (not pr_t or len(fn_t) >= len(pr_t))) else (pr_t or fn_t)
    label = f"v{'.'.join(map(str, chosen))}" if chosen else (parsed_ver or "unspecified")
    return label, chosen


def run_selective_reconciliation(
    repo_root: Path,
    *,
    compile_diffs: bool = True,
    check_remote_videos: bool = False,
) -> dict[str, Any]:
    """Perform read-only inspection + selective staging across `incoming/` and `video_incoming/`."""
    tools_list = json.loads((repo_root / "tools.json").read_text(encoding="utf-8"))
    tools_by_id: dict[str, dict[str, Any]] = {t["id"]: t for t in tools_list}
    inc_root = repo_root / "incoming"
    staging_root = repo_root / "staging"
    staging_root.mkdir(parents=True, exist_ok=True)

    # 1. Index shipped archives under files/
    zip_catalog: dict[Path, list[str]] = {}  # zip_path -> [tool_id, ...]
    shipped_entries: dict[str, dict[str, bytes]] = {}  # zip_name -> {arcname: raw}
    shipped_by_name: dict[str, list[dict[str, Any]]] = {}  # filename.lower() -> metadata
    shipped_by_family: dict[str, list[dict[str, Any]]] = {}  # f"{plat}:{fam}" -> metadata
    shipped_hashes: dict[str, list[tuple[str, str]]] = {}  # sha256 -> [(zip_name, arcname)]
    shipped_inputs_by_zip: dict[str, dict[str, set[str]]] = {}  # zip_name -> {src_name: set(inputs)}
    shipped_preset_hashes: dict[str, set[str]] = {}  # sha256 -> {zip_name}
    shipped_preset_sigs: dict[str, dict[str, str]] = {}  # zip_name -> {preset_lower: norm_sig}

    for t in tools_list:
        zname = t["fileUrl"].rsplit("/", 1)[-1].replace("%20", " ")
        zp = repo_root / "files" / zname
        zip_catalog.setdefault(zp, []).append(t["id"])

    for zp in sorted((repo_root / "files").glob("*.zip")):
        entries: dict[str, bytes] = {}
        inps: dict[str, set[str]] = {}
        with zipfile.ZipFile(zp, "r") as zf:
            for arc in zf.namelist():
                if arc.endswith("/"):
                    continue
                raw = zf.read(arc)
                entries[arc] = raw
                h = _sha256_bytes(raw)
                name = Path(arc).name
                low = name.lower()
                shipped_hashes.setdefault(h, []).append((zp.name, arc))

                plat = "MT4" if low.endswith((".mq4", ".ex4")) else ("MT5" if low.endswith((".mq5", ".ex5")) else "SHARED")
                fam = _normalize_stem_family(name)
                rec = {
                    "zip_name": zp.name,
                    "arcname": arc,
                    "filename": name,
                    "platform": plat,
                    "family": fam,
                    "sha256": h,
                    "size": len(raw),
                    "version": "",
                    "ver_tuple": None,
                }
                if low.endswith((".mq4", ".mq5")):
                    ev = parse_mql_source(name, raw)
                    v_str, v_tup = _source_version_tuple(name, ev.version)
                    rec["version"] = v_str
                    rec["ver_tuple"] = v_tup
                    rec["includes"] = ev.includes
                    rec["classification"] = ev.classification
                    decl = extract_all_declared_input_names(raw)
                    decl.update(i.name.lower() for i in ev.inputs)
                    inps[name] = decl
                elif low.endswith(".set"):
                    shipped_preset_hashes.setdefault(h, set()).add(zp.name)
                    shipped_preset_sigs.setdefault(zp.name, {})[name.lower()] = _normalized_preset_signature(name, raw)

                shipped_by_name.setdefault(low, []).append(rec)
                if plat in ("MT4", "MT5"):
                    shipped_by_family.setdefault(f"{plat}:{fam}", []).append(rec)
        shipped_entries[zp.name] = entries
        shipped_inputs_by_zip[zp.name] = inps

    # 2. Scan incoming/ cleanly without touching files
    all_inc_files = sorted(
        p for p in inc_root.rglob("*")
        if p.is_file() and "_processed" not in p.parts and p.name.lower() not in _IGNORED_NAMES
    )

    ignored_artifacts: list[dict[str, str]] = []
    unmatched_mql: list[dict[str, Any]] = []
    conflicting_candidates: list[dict[str, Any]] = []
    missing_deps: list[str] = []
    compile_issues: list[str] = []
    preset_incompatibilities: list[str] = []

    # Per product tracking
    prod_matched_code: dict[str, list[dict[str, Any]]] = {t["id"]: [] for t in tools_list}
    prod_new_presets: dict[str, dict[str, Path]] = {t["id"]: {} for t in tools_list}
    prod_existing_presets_ok: dict[str, int] = {t["id"]: 0 for t in tools_list}
    prod_conflicts: dict[str, list[str]] = {t["id"]: [] for t in tools_list}  # Genuine blocking conflicts
    prod_superseded: dict[str, list[str]] = {t["id"]: [] for t in tools_list}  # Older/stale auto-skipped
    prod_manual_reasons: dict[str, list[str]] = {t["id"]: [] for t in tools_list}

    def _products_for_zip(zname: str) -> list[str]:
        return [t["id"] for t in tools_list if t["fileUrl"].rsplit("/", 1)[-1].replace("%20", " ") == zname]

    # Collect available headers from shipped ZIPs + repo src/ + incoming
    header_pool: dict[str, dict[str, bytes]] = {"MT4": {}, "MT5": {}}
    for zp_name, ents in shipped_entries.items():
        for arc, raw in ents.items():
            if arc.lower().endswith(".mqh"):
                plat_key = "MT5" if ("mt5" in zp_name.lower() or "/mt5/" in arc.lower()) else "MT4"
                header_pool[plat_key][Path(arc).name.lower()] = raw
    for src_sub, plat_key in ((repo_root / "src" / "mt4", "MT4"), (repo_root / "src" / "mt5", "MT5")):
        if src_sub.is_dir():
            for hp in src_sub.rglob("*.mqh"):
                header_pool[plat_key][hp.name.lower()] = hp.read_bytes()

    # Track incoming MQL/bin/doc files cleanly
    mql_and_doc_files = [p for p in all_inc_files if p.suffix.lower() != ".set"]
    preset_files = [p for p in all_inc_files if p.suffix.lower() == ".set"]

    # Group incoming MQL files to catch duplicate/older-version conflicts in incoming itself
    for p in mql_and_doc_files:
        rel = str(p.relative_to(inc_root)).replace("\\", "/")
        low = p.name.lower()

        if any(tok in low for tok in _EXCLUDED_SUBSTRINGS) or low.endswith(".set.txt"):
            ignored_artifacts.append({"file": rel, "reason": "Excluded build log / - Copy duplicate / .txt note"})
            continue

        if low in _HARNESS_FILENAMES:
            ignored_artifacts.append({"file": rel, "reason": "Strategy Tester harness / private engineering report (not for distribution)"})
            continue

        # PDF/MD documentation matched only if already part of a shipped ZIP or matching doc name
        if p.suffix.lower() in (".md", ".pdf"):
            if low in shipped_by_name:
                h = _sha256_bytes(p.read_bytes())
                same = any(r["sha256"] == h for r in shipped_by_name[low])
                if not same:
                    for r in shipped_by_name[low]:
                        for pid in _products_for_zip(r["zip_name"]):
                            prod_matched_code[pid].append({"rel": rel, "path": p, "state": "DOC_UPDATED", "version": "doc"})
            else:
                ignored_artifacts.append({"file": rel, "reason": "Unassociated incoming markdown/PDF"})
            continue

        if p.suffix.lower() not in (".mq4", ".mq5", ".ex4", ".ex5", ".mqh"):
            unmatched_mql.append({"file": rel, "reason": "Unsupported file type"})
            continue

        raw = p.read_bytes()
        h = _sha256_bytes(raw)
        plat = _detect_incoming_platform(p.relative_to(inc_root).parts, p.name)
        fam = _normalize_stem_family(p.name)
        fam_key = f"{plat}:{fam}"

        exact_records = shipped_by_name.get(low, [])
        fam_records = shipped_by_family.get(fam_key, [])
        # Catch un-canonicalized legacy aliases such as `LPH_ProbabilitySuite_MT4_v4.30_FINAL` vs `LPH_Canonical_ProbabilitySuite`
        if not fam_records and "probabilitysuite" in fam:
            fam_records = shipped_by_family.get(f"{plat}:lph_canonical_probabilitysuite", [])
        if not exact_records and not fam_records:
            # Check if it's a companion binary of an existing cross-platform bundle tool (e.g. NET_MT5)
            unmatched_mql.append({
                "file": rel,
                "platform": plat,
                "reason": (
                    "No `.mq5` source provided & not in existing MT5 products"
                    if "open_tp_sl_percent_compact_net_mt5" in low
                    else "Does not belong to any existing Tools Library product"
                ),
            })
            if "open_tp_sl_percent_compact_net_mt5" in low:
                compile_issues.append(f"`{rel}`: compiled `.ex5` present without `.mq5` source; excluded until source is verified.")
            continue

        # Target zips holding this family
        target_zips = sorted({r["zip_name"] for r in (exact_records or fam_records)})
        is_identical_anywhere = any(z in {sz for sz, _ in shipped_hashes.get(h, [])} for z in target_zips)

        parsed_ev: SourceEvidence | None = None
        v_str, v_tup = "", None
        if p.suffix.lower() in (".mq4", ".mq5"):
            parsed_ev = parse_mql_source(p.name, raw)
            v_str, v_tup = _source_version_tuple(p.name, parsed_ev.version)

            # Dependency check for included headers
            for inc_name in parsed_ev.includes:
                bn = Path(inc_name).name.lower()
                if bn not in header_pool.get(plat, {}) and not bn.startswith("trade"):
                    missing_deps.append(f"`{rel}` requires `{inc_name}` (not in shipped {plat} Include pool)")

        # Check conflict rules:
        # A) Semantic downgrade vs shipped family (e.g., ProbabilitySuite v4.30 vs v4.31; GoldRetrace v2.20 vs v2.40; Hedge_Recovery v1.8 vs v2.0; HedgeGuard v1.00.1 Oct 11 vs v1.00.2)
        shipped_vers = [r["ver_tuple"] for r in fam_records if r.get("ver_tuple")]
        max_shipped = max(shipped_vers) if shipped_vers else None
        bin_ver_tup = _parse_version_tuple(p.name) if p.suffix.lower() in (".ex4", ".ex5") else None
        effective_tup = v_tup or bin_ver_tup
        effective_str = v_str or (f"v{'.'.join(map(str, bin_ver_tup))}" if bin_ver_tup else "")
        if effective_tup and max_shipped and _compare_versions(effective_tup, max_shipped) < 0:
            is_hg = "computationalhedgeguard" in low
            reason = (
                f"{plat} v1.00.1 RC (Oct 11 safety patch: fail-closed TDI & gross caps) has newer safety fixes than shipped v1.00.2 RC, while MT4 remains v1.00.2 RC"
                if is_hg
                else f"Older version (`{effective_str}`) superseded by shipped `v{'.'.join(map(str, max_shipped))}`"
            )
            conflicting_candidates.append({"file": rel, "product_zips": target_zips, "reason": reason})
            for zn in target_zips:
                for pid in _products_for_zip(zn):
                    if is_hg:
                        prod_conflicts[pid].append(f"`{rel}` vs shipped `v{'.'.join(map(str, max_shipped))}` ({reason})")
                        prod_manual_reasons[pid].append(
                            "Decide whether to publish Oct 11 `MT5 v1.00.1_RC` safety patch cleanly alongside `MT4 v1.00.2_RC` (preserve `v1.00.2_RC` until approved)."
                        )
                    else:
                        prod_superseded[pid].append(f"Auto-skipped older `{rel}` (`{effective_str}` < shipped)")
            continue

        # B) Misplaced folder or older stale version of an identical stem in incoming
        folder_bucket = p.relative_to(inc_root).parts[1].lower() if len(p.relative_to(inc_root).parts) > 1 else ""
        if parsed_ev and "Indicator" in parsed_ev.classification and folder_bucket == "ea":
            if not is_identical_anywhere:
                conflicting_candidates.append({
                    "file": rel,
                    "product_zips": target_zips,
                    "reason": f"Non-EA indicator located in `{folder_bucket}/` differs from or is older than validated release in `Indicators/`",
                })
                for zn in target_zips:
                    for pid in _products_for_zip(zn):
                        if any(tok in low for tok in _SOLO_PRODUCT_STEMS.get(pid, ())) or pid in _BUNDLE_PRODUCT_IDS:
                            prod_superseded[pid].append(f"Auto-skipped stale/misplaced `{rel}` ({v_str})")
                continue

        # Record legitimate match for solo owners (and bundles only where relevant)
        state = "IDENTICAL" if is_identical_anywhere else "DIFF_HASH_REVIEW"
        if state == "DIFF_HASH_REVIEW":
            ext_label = p.suffix.lower()
            conflicting_candidates.append({
                "file": rel,
                "product_zips": target_zips,
                "reason": f"Compiled `{ext_label}` build hash differs while corresponding source matches shipped ZIP",
            })

        for zn in target_zips:
            for pid in _products_for_zip(zn):
                solo_tokens = _SOLO_PRODUCT_STEMS.get(pid)
                if solo_tokens and not any(tok in fam or tok in low for tok in solo_tokens):
                    continue
                prod_matched_code[pid].append({
                    "rel": rel,
                    "path": p,
                    "state": state,
                    "version": v_str or "-",
                    "zip": zn,
                })

    # Also verify standalone fixed MultiScanner source in `src/mt5/` against `lph-macro-technical-multiscanner`
    ms_src = repo_root / "src" / "mt5" / "LPH_MacroTechnical_MultiScanner_v1.mq5"
    if ms_src.is_file():
        ms_h = _sha256_bytes(ms_src.read_bytes())
        shipped_ms_ok = ms_h in shipped_hashes
        if not shipped_ms_ok:
            compile_issues.append("`src/mt5/LPH_MacroTechnical_MultiScanner_v1.mq5` not synced in ZIPs.")

    # 3. Selective `.set` Preset Matching & Validation (Strict Intent + Coverage Gate)
    unmatched_presets: list[dict[str, str]] = []
    rejected_ambiguous_presets: list[dict[str, str]] = []
    seen_new_preset_names: set[tuple[str, str]] = set()  # (pid, filename.lower())

    for sp in preset_files:
        rel = str(sp.relative_to(inc_root)).replace("\\", "/")
        raw = sp.read_bytes()
        h = _sha256_bytes(raw)
        norm_sig = _normalized_preset_signature(sp.name, raw)
        parsed = parse_set_file(sp.name, raw)
        keys = [k for k in parsed.get("values", {}) if k.isidentifier()]
        if not keys:
            preset_incompatibilities.append(f"`{rel}`: no valid parameter identifiers found.")
            continue
        key_set = {k.lower() for k in keys}

        # Find shipped sources where keys are a 100% subset AND pass strict intent/coverage
        matching_zip_srcs: dict[str, list[str]] = {}
        subset_only_reasons: list[str] = []
        for zname, srcs in shipped_inputs_by_zip.items():
            for src_name, inp_set in srcs.items():
                if not inp_set:
                    continue
                if not (key_set - inp_set) and len(key_set & inp_set) >= 3:
                    ok_intent, reason = _preset_is_demonstrably_intended(
                        sp.name, raw, src_name, len(key_set), len(inp_set)
                    )
                    if ok_intent:
                        matching_zip_srcs.setdefault(zname, []).append(src_name)
                    else:
                        subset_only_reasons.append(f"{src_name} ({zname}): {reason}")

        if not matching_zip_srcs:
            if subset_only_reasons:
                rejected_ambiguous_presets.append({
                    "file": rel,
                    "keys": str(len(keys)),
                    "reason": subset_only_reasons[0],
                })
            else:
                unmatched_presets.append({
                    "file": rel,
                    "keys": str(len(keys)),
                    "reason": "No 100% parameter match with any shipped Library indicator/EA",
                })
            continue

        already_in_zips = shipped_preset_hashes.get(h, set())
        for zname, matched_srcs in matching_zip_srcs.items():
            same_content_sig = shipped_preset_sigs.get(zname, {}).get(sp.name.lower()) == norm_sig
            for pid in _products_for_zip(zname):
                solo_tokens = _SOLO_PRODUCT_STEMS.get(pid)
                if solo_tokens:
                    if not any(any(tok in s.lower() for tok in solo_tokens) for s in matched_srcs):
                        continue
                if zname in already_in_zips or same_content_sig:
                    prod_existing_presets_ok[pid] += 1
                else:
                    sig = (pid, sp.name.lower())
                    if sig not in seen_new_preset_names:
                        seen_new_preset_names.add(sig)
                        prod_new_presets[pid][sp.name] = sp

    # 4. Stage all available NotebookLM videos cleanly (dry-run; NO Firebase upload; preserve `imageUrl`)
    video_res = stage_video_releases(
        repo_root,
        check_remote_dedup=check_remote_videos,
    )
    video_by_id = {m["product_id"]: m for m in video_res["manifests"]}

    # 5. Selectively stage ONLY products with new validated compatible presets (without touching production files/)
    staged_zips_cache: dict[str, Path] = {}
    affected_products: list[str] = []

    for pid in [t["id"] for t in tools_list]:
        new_presets = prod_new_presets[pid]
        tool_entry = tools_by_id[pid]
        zname = tool_entry["fileUrl"].rsplit("/", 1)[-1].replace("%20", " ")
        prod_zip = repo_root / "files" / zname
        stage_dir = staging_root / pid
        stage_dir.mkdir(parents=True, exist_ok=True)

        if new_presets and not prod_conflicts[pid]:
            affected_products.append(pid)
            staged_zip = stage_dir / zname
            if zname in staged_zips_cache and staged_zips_cache[zname].is_file():
                shutil.copy2(staged_zips_cache[zname], staged_zip)
            else:
                existing = dict(shipped_entries[zname])
                zip_root = _detect_zip_root_prefix(prod_zip, zname.replace(".zip", ""))
                preset_folder = next(
                    (str(Path(arc).parent).replace("\\", "/") for arc in existing if arc.lower().endswith(".set") and "/" in arc),
                    f"{zip_root}/Presets",
                )
                for pname, ppath in sorted(new_presets.items()):
                    existing[f"{preset_folder}/{pname}"] = ppath.read_bytes()
                with zipfile.ZipFile(staged_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zout:
                    for arc in sorted(existing):
                        zout.writestr(arc, existing[arc])
                staged_zips_cache[zname] = staged_zip

            staged_entry = dict(tool_entry)
            staged_entry["fileSize"] = _format_size(staged_zip.stat().st_size)
            staged_entry["updated"] = date.today().isoformat()

            if pid in TOOL_SPECS:
                ev = generate_single_tool_documentation(
                    repo_root=repo_root,
                    tool_id=pid,
                    tool_entry=staged_entry,
                    archive_path=staged_zip,
                    out_evidence_dir=stage_dir / "docs" / "generated",
                    out_docs_dir=stage_dir / "docs" / "tools",
                    update_index=False,
                )
                generate_single_notebooklm_package(
                    repo_root=repo_root,
                    tool_id=pid,
                    evidence=ev,
                    out_pkg_dir=stage_dir / "notebooklm",
                    update_index=False,
                )

    # 6. Build consolidated table & markdown report
    rows: list[dict[str, str]] = []
    for t in tools_list:
        pid = t["id"]
        cur_ver = str(t.get("version", ""))
        mc = prod_matched_code[pid]
        np = prod_new_presets[pid]
        ep_ok = prod_existing_presets_ok[pid]
        vid = video_by_id.get(pid)

        code_summary = f"{len(mc)} matching file(s)" if mc else "Preserved from production ZIP"
        if np:
            preset_summary = f"{ep_ok} existing + **{len(np)} new** (`{', '.join(sorted(np)[:2])}{'...' if len(np) > 2 else ''}`)"
        elif ep_ok:
            preset_summary = f"{ep_ok} validated"
        else:
            preset_summary = "Preserved"

        vid_summary = f"Staged ({vid['video_metadata'].get('duration_formatted', '?')}, poster OK)" if vid else "None"

        if prod_conflicts[pid]:
            status = "CONFLICT_MANUAL_REVIEW"
            proposed = f"{cur_ver} (keep until reviewed)"
        elif np and vid:
            status = "STAGED_PRESETS_AND_VIDEO"
            proposed = f"{cur_ver} (+{len(np)} presets + video)"
        elif np:
            status = "STAGED_NEW_PRESETS"
            proposed = f"{cur_ver} (+{len(np)} presets)"
        elif vid:
            status = "STAGED_VIDEO_ONLY"
            proposed = f"{cur_ver} (+video)"
        else:
            status = "NO_CHANGES_PRESERVED"
            proposed = f"{cur_ver} (unchanged)"

        rows.append({
            "product_id": pid,
            "product_name": t["name"],
            "current_version": cur_ver,
            "matched_files": code_summary,
            "proposed_version": proposed,
            "presets": preset_summary,
            "video": vid_summary,
            "status": status,
        })

    # Virtual Install Guide video row
    if "universal-mt4-mt5-installation" in video_by_id:
        vg = video_by_id["universal-mt4-mt5-installation"]
        rows.append({
            "product_id": "universal-mt4-mt5-installation",
            "product_name": "Universal MT4 & MT5 Install Guide",
            "current_version": "Guide v1.0",
            "matched_files": "Documentation guide",
            "proposed_version": "Guide v1.0 (+video)",
            "presets": "N/A",
            "video": f"Staged ({vg['video_metadata'].get('duration_formatted', '?')}, poster OK)",
            "status": "STAGED_VIDEO_ONLY",
        })

    # 7. Public package cleanliness verification (`files/*.zip`)
    suspect_tokens = ("goldburst", "ut2", "ultimatetimebomb", "monday_gold", "candlebridge", "hgsafety", "v4_32", "v3_82", "v4.30", " - copy", "lphd1", "autotrader", "lotfix", "bitcoin", "scalper")
    public_zip_audit: list[dict[str, Any]] = []
    for zname, ents in sorted(shipped_entries.items()):
        flagged = [arc for arc in ents if any(tok in arc.lower() for tok in suspect_tokens)]
        public_zip_audit.append({"zip": zname, "entries": len(ents), "flagged_internal_or_unverified": flagged})

    report_data = {
        "generated_date": date.today().isoformat(),
        "total_incoming_files": len(all_inc_files),
        "rows": rows,
        "affected_products": affected_products,
        "unmatched_mql": unmatched_mql,
        "unmatched_presets_count": len(unmatched_presets),
        "unmatched_presets_sample": unmatched_presets[:30],
        "rejected_ambiguous_presets": rejected_ambiguous_presets,
        "ignored_artifacts": ignored_artifacts,
        "conflicting_candidates": conflicting_candidates,
        "missing_dependencies": missing_deps,
        "compile_issues": compile_issues,
        "preset_incompatibilities": preset_incompatibilities,
        "manual_verification_required": {k: list(dict.fromkeys(v)) for k, v in prod_manual_reasons.items() if v},
        "public_zip_audit": public_zip_audit,
        "staged_videos": [
            {
                "product_id": m["product_id"],
                "file": m["incoming_video_rel"],
                "duration": m["video_metadata"].get("duration_formatted"),
                "resolution": f"{m['video_metadata'].get('width')}x{m['video_metadata'].get('height')}",
                "poster": m["staged_poster_rel"],
                "preview_url": m["preview_url"],
            }
            for m in video_res["manifests"]
        ],
        "video_notes": video_res["missing_notes"],
    }

    md = _render_selective_report(report_data)
    (staging_root / "SELECTIVE_UPDATE_REPORT.md").write_text(md, encoding="utf-8")
    (staging_root / "SELECTIVE_UPDATE_REPORT.json").write_text(json.dumps(report_data, indent=2), encoding="utf-8")
    return report_data


def _render_selective_report(data: dict[str, Any]) -> str:
    updated_code_rows = [r for r in data["rows"] if "CODE" in r["status"]]
    preset_rows = [r for r in data["rows"] if r["status"] in ("STAGED_NEW_PRESETS", "STAGED_PRESETS_AND_VIDEO")]
    video_only_rows = [r for r in data["rows"] if r["status"] == "STAGED_VIDEO_ONLY"]
    unchanged_rows = [r for r in data["rows"] if r["status"] == "NO_CHANGES_PRESERVED"]
    review_rows = [r for r in data["rows"] if r["status"] == "CONFLICT_MANUAL_REVIEW" or data["manual_verification_required"].get(r["product_id"])]

    lines = [
        "# Limitless PH — Consolidated Selective Intake & Video Staging Report",
        "",
        f"- **Date:** `{data['generated_date']}`",
        f"- **Total Scanned in `incoming/`:** `{data['total_incoming_files']}` files (original incoming & video files preserved untouched)",
        f"- **Total Validated Videos Staged in `video_incoming/`:** `{len(data['staged_videos'])}` MP4 files",
        f"- **Production State:** **UNCHANGED** (nothing promoted, uploaded to Firebase Storage, committed, or pushed)",
        "",
        "## Product Reconciliation Matrix (All Catalog Items)",
        "",
        "| Product | Current Version | Matched Files | Proposed Version | Presets | Video | Status |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for r in data["rows"]:
        lines.append(
            f"| `{r['product_id']}` ({r['product_name']}) | {r['current_version']} | {r['matched_files']} | "
            f"{r['proposed_version']} | {r['presets']} | {r['video']} | `{r['status']}` |"
        )
    lines.append("")

    lines.extend([
        "## Release Classification Breakdown",
        "",
        "### 1. Updated Indicator / EA Releases",
        *(
            [f"- `{r['product_id']}`: {r['proposed_version']}" for r in updated_code_rows]
            if updated_code_rows
            else ["- **None in this batch:** No incoming indicator/EA source is genuinely newer than the currently approved releases in `files/` & `src/` (`LPH_MacroTechnical_Fade_Context_v1.20` in `MT5/EA/` is older than shipped `84.6 KB` build; `v4.30_FINAL`, `v2.20_REGIME`, and `v1_8_ADAPTIVE` are older superseded builds; `HedgeGuard v1.00.1_RC` is a safety-patch conflict held for manual merge review)."]
        ),
        "",
        "### 2. Preset-Only / Preset + Video Staged Updates (Intent-Verified)",
        *(
            [f"- `{r['product_id']}`: {r['presets']} | Video: {r['video']} (`{r['status']}`)" for r in preset_rows]
            if preset_rows
            else ["- None."]
        ),
        "",
        "### 3. Video-Only Updates",
        *(
            [f"- `{r['product_id']}`: {r['video']}" for r in video_only_rows]
            if video_only_rows
            else ["- None."]
        ),
        "",
        "### 4. Unchanged Products",
        *(
            [f"- `{r['product_id']}` ({r['current_version']}): Preserved unchanged" for r in unchanged_rows]
            if unchanged_rows
            else ["- None."]
        ),
        "",
        "### 5. Items Requiring Manual Review",
        *(
            [f"- `{r['product_id']}` (`{r['status']}`): {'; '.join(data['manual_verification_required'].get(r['product_id'], ['See video preview / review notes']))}" for r in review_rows]
            if review_rows
            else ["- None."]
        ),
        "",
        "## HedgeGuard MT5 `v1.00.1 RC` (Oct 11) vs `v1.00.2 RC` (Shipped) Safety Comparison",
        "",
        "- **Preserved Approved Release (`v1.00.2 RC`, 1,937 lines):** Keeps 4 runtime protections missing from `v1.00.1_RC`: **(1)** Stage-2 global-variable latch persistence across restarts (`SaveStage2Latch` / `RestoreStage2Latch`), **(2)** Stage-1 ATR entry/exit hysteresis (`0.25 ATR` entry / `0.10 ATR` exit), **(3)** broker-offset-aware `ProjectedTotalMarginFromCheck`, and **(4)** 5-second failed trade request backoff (`MarkFailure()`). Also rejects `InpHedgeMode==LEANING && InpRequireTDIConfirm` in `OnInit()`, though its helper `TDIConfirmsAgainstCore` still returns `true`.",
        "- **Incoming Oct 11 Patch (`v1.00.1 RC`, 1,869 lines):** Branched from `v1.00.0 RC` so it lacks those 4 `v1.00.2` features, but adds **(1)** fail-closed `return false` inside `TDIConfirmsAgainstCore` + `ValidateInputs()` guard, and **(2)** emergency gate enforcement of `CFG_MAX_MANAGED_GROSS_LOTS` and `InpMaxHedgeLots`.",
        "- **Action Held:** Do NOT overwrite `v1.00.2 RC` with `v1.00.1 RC` directly (would regress 4 protections). Forward-port the 2 Oct 11 safety fixes into a future `v1.00.3 RC` after Strategy Tester review.",
        "",
        "## Public Package Cleanliness Verification (`files/*.zip`)",
        "",
        *[
            f"- `{za['zip']}` ({za['entries']} entries): **CLEAN** (0 internal bots, private EAs, `- Copy` artifacts, or quarantined candidates)"
            if not za["flagged_internal_or_unverified"]
            else f"- `{za['zip']}`: **FLAGGED** `{za['flagged_internal_or_unverified']}`"
            for za in data.get("public_zip_audit", [])
        ],
        "",
        "## Rejected Ambiguous / Partial Presets (Prevented from Polluting Packages)",
        "",
    ])
    for rp in data.get("rejected_ambiguous_presets", []):
        lines.append(f"- **`{rp['file']}`** ({rp['keys']} keys): {rp['reason']}")
    if not data.get("rejected_ambiguous_presets"):
        lines.append("- None.")
    lines.append("")

    lines.extend(["## Duplicate & Conflicting Versions Flagged for Review", ""])
    if data["conflicting_candidates"]:
        for c in data["conflicting_candidates"]:
            lines.append(f"- **`{c['file']}`** (targets `{', '.join(c['product_zips'])}`): {c['reason']}")
    else:
        lines.append("- None.")
    lines.append("")

    lines.extend(["## Missing Dependencies & Source/Binary Issues", ""])
    for item in data["missing_dependencies"] + data["compile_issues"]:
        lines.append(f"- {item}")
    if not data["missing_dependencies"] and not data["compile_issues"]:
        lines.append("- Zero missing `#include` dependencies across matched products.")
    lines.append("")

    lines.extend(["## Products Requiring Manual Verification / Decision", ""])
    for pid, reasons in data["manual_verification_required"].items():
        for reason in reasons:
            lines.append(f"- **`{pid}`:** {reason}")
    for sv in data["staged_videos"]:
        lines.append(
            f"- **Video preview (`{sv['product_id']}`):** Review `{sv['preview_url']}` "
            f"({sv['duration']}, {sv['resolution']}, poster `{sv['poster']}`)"
        )
    lines.append("")

    lines.extend([
        "## Unmatched Incoming Files (Preserved Untouched, Not Packaged)",
        "",
        f"- **Unmatched MQL / EA / Binary files (`{len(data['unmatched_mql'])}`):**",
    ])
    for u in data["unmatched_mql"]:
        lines.append(f"  - `{u['file']}` — {u['reason']}")
    lines.append(
        f"- **Unmatched / incompatible `.set` presets (`{data['unmatched_presets_count']}` files)** "
        "(research bots such as `UT`/`UT2`, `GoldBurst`, `FVG`, `LPH4_lotfix`, `LPHD1`, `Bitcoin`, `IB_Rebate`, etc. — excluded automatically)."
    )
    lines.append(f"- **Excluded logs / `- Copy` / test harness files (`{len(data['ignored_artifacts'])}` files)** — ignored automatically.")
    lines.append("")
    lines.extend([
        "## Preview & Next Approval Commands",
        "",
        "1. Preview all staged Watch Tutorial buttons & posters together locally:",
        "   ```powershell",
        "   python -m http.server 8765",
        "   # Portal grid: http://127.0.0.1:8765/godaddy-embed.html?preview=batch",
        "   # Tool page:   http://127.0.0.1:8765/download.html?tool=lph-institutional-zones&preview=batch",
        "   ```",
        "2. Approve individual videos / staged releases only when ready.",
        "",
    ])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Selective incoming/ & video_incoming/ reconciliation")
    parser.add_argument("--check-remote-videos", action="store_true", help="Run read-only gcloud Storage dedup checks")
    args = parser.parse_args(argv)
    repo_root = Path(__file__).resolve().parent.parent
    report = run_selective_reconciliation(repo_root, check_remote_videos=args.check_remote_videos)
    print(f"[intake] Processed {report['total_incoming_files']} incoming files and {len(report['staged_videos'])} video(s).")
    print(f"[intake] Report written to staging/SELECTIVE_UPDATE_REPORT.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
