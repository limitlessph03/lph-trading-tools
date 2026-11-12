# Limitless PH Tools Library — Final Release-Readiness Report

**Date:** 2026-11-12  
**Branch / Scope:** Local working tree at `lph-trading-tools` (NO production push or deployment executed)

---

## 1. Individual Download Isolation vs Explicit Bundles

Every single featured indicator's Download button delivers **only that product and its required dependencies**. Optional companion tools and multi-tool workspace templates remain separated into standalone archives or explicitly labeled bundle downloads:

| Portal Entry (`tools.json` ID) | Classification | Archive (`files/`) | Size | Required Contents Only? |
| :--- | :--- | :--- | :--- | :--- |
| `lph-extension-probability-map` | **Solo Featured** | `LPH_ProbabilitySuite.zip` | 597 KB | **Yes** — Verified MT4 `v4.31` & MT5 `v4.31` + canonical PDFs only (`Quant Radar` & `ExtensionProbabilityMap_EA` separated; unverified `v4.32` quarantined in `candidates/`) |
| `lph-gold-retrace-probability` | **Solo Featured** | `LPH_Gold_Retrace_Probability_MT4_MT5.zip` | 237 KB | **Yes** — MT4 `v2.40` & MT5 `v2.50` in `Experts/` only |
| `lph-trendfib-volume-confluence` | **Solo Featured** | `LPH_Auto_TrendFib_Volume_Confluence.zip` | 136 KB | **Yes** — TrendFib MT4/MT5 + 4 TrendFib `.set` presets + PDF guide + settings PNG (multi-indicator `.tpl` moved to bundle) |
| `lph-institutional-zones` | **Solo Featured** | `LPH_Institutional_Zones.zip` | 997 KB | **Yes** — Zones `v1.20` MT4/MT5 + StaticProfile/Histogram/NoAlerts variants + 7 Zones `.set` presets |
| `lph-macro-technical-multiscanner` | **Solo Featured** | `LPH_MacroTechnical_MultiScanner.zip` | 659 KB | **Yes** — Fade Context `v1.20`, **source-fixed** MultiScanner `v1`, required `MacroBridge_EA`, platform `.mqh` headers, presets & docs (`LPH4` & `Quant Radar` separated) |
| `lph-paxg-orderbook-dashboard` | **Solo Featured** | `LPH_PAXG_OrderBook_Dashboard.zip` | 241 KB | **Yes** — PAXG `PRICE_WALLS_FIXED` + `CLUSTER_MODE` EA + `PAXG_Dashboard` + 2 PAXG `.set` presets |
| `lph-computational-hedge-guard` | **Solo Featured (Active EA)** | `LPH Computational hedge.zip` | 20.8 MB | **Yes** — MT4 + MT5 `v1.00.2_RC` binaries/sources + PDF + hero banner + MP4 + RC warning README |
| `lph-analysis-risk-utilities` | **Explicit Bundle** | `MT4_LPH_Institutional_Indicators_and_EAs.zip` | 5.1 MB | Labeled grouped MT4 bundle (zero `- Copy` artifacts) |
| `lph-mt4-indicator-library` | **Explicit Bundle** | `MT4_LPH_Institutional_Indicators_and_EAs.zip` | 5.1 MB | Labeled grouped MT4 bundle |
| `lph-mt4-complete-suite` | **Explicit Bundle** | `MT4_LPH_Institutional_Indicators_and_EAs.zip` | 5.1 MB | Labeled complete MT4 bundle |
| `lph-institutional-templates` | **Explicit Bundle** | `MT4_LPH_Institutional_Indicators_and_EAs.zip` | 5.1 MB | Labeled grouped workspace bundle containing `.tpl` template dependencies |
| `lph-mt5-indicator-library` | **Explicit Bundle** | `LPH_MT5_Indicators.zip` (+ root `MT5 Indicators.zip`) | 1.2 MB | Labeled grouped MT5 indicator library (`v4.31` verified + source-fixed `MultiScanner_v1` + MQL5-safe `Core.mqh` & `MQL4Compat.mqh`) |
| `lph-mt5-tools` | **Explicit Bundle** | `LPH_MT5_Analysis_and_Risk_Utilities.zip` (+ root `MT5 EAs.zip`) | 575 KB | Labeled grouped MT5 Expert-format utilities (no stray `.ex4` binaries) |
| *(Separated Companion)* | **Optional Standalone** | `LPH_MultiPair_Quant_Radar.zip` | Built | Active `Multi-Pair_Quant_Radar` `v3.81` (MT4 & MT5) |
| *(Separated Companion)* | **Optional Standalone** | `LPH_ExtensionProbabilityMap_EA.zip` | Built | Standalone `LPH_ExtensionProbabilityMap_EA` (MT4 `v1.21` / MT5 `v1.20`) |

---

## 2. Version Reconciliation & Quarantine Summary

| Product / Module | Production Shipped | Quarantined Candidate (`candidates/`) | Rationale |
| :--- | :--- | :--- | :--- |
| **Canonical Probability Suite (MT4 & MT5)** | **MT4 `v4.31` + MT5 `v4.31`** (`.ex4`/`.mq4`, `.ex5`/`.mq5`) | `LPH_Canonical_ProbabilitySuite_MT5_v4_32_UI_CANDIDATE` (`candidates/lph-extension-probability-map/MT5/`) | Production preserves verified `v4.31` on both platforms; `v4.32 UI Candidate` remains quarantined until interactive chart HUD verification completes. |
| **MacroTechnical MultiScanner (`v1`)** | **`v1.20` suite + fixed `LPH_MacroTechnical_MultiScanner_v1.{mq5,ex5}`** (`src/mt5/`) | None | Added `LphClassifyMacroForSymbol(...)` adapter in `.mq5`; now compiles `0 errors, 0 warnings` against included `LPH_MacroTechnical_Core.mqh`. |
| **Computational Hedge Guard** | **`v1.00.2 RC`** | None | Ships compiled `.ex4`/`.ex5`; retains explicit RC disclosure regarding `TDIConfirmsAgainstCore` (`true`) vs `v1.00.1_RC` fail-closed (`false`). |

---

## 3. Compilation, Preset, Runtime & Pipeline Verification Status

1. **Isolated MetaEditor64 Source Compilation (`LPH_MacroTechnical_MultiScanner.zip` & `LPH_MT5_Indicators.zip`):**
   - `LPH_MacroTechnical_MultiScanner.zip`: **3 / 3 MT5 `.mq5` sources compiled cleanly (`0 errors, 0 warnings`)** in an isolated sandbox using only shipped `.mqh` headers (`LPH_MacroBridge_EA.mq5`, `LPH_MacroTechnical_Fade_Context_v1.20.mq5`, `LPH_MacroTechnical_MultiScanner_v1.mq5`).
   - `LPH_MT5_Indicators.zip`: **21 / 21 MT5 `.mq5` sources compiled cleanly (`0 errors`)** in an isolated sandbox using only shipped `.mqh` headers (including `LPH_Canonical_ProbabilitySuite_MT5_v4_31.mq5` and `LPH_MacroTechnical_MultiScanner_v1.mq5`).
2. **Automated Verification Suite (`tests/test_pipeline.py`):**
   - Covers MQL static/parity parsing, `tools.json` + archive integrity, MT5 `.mqh` / no-`.ex4` invariants, verified `v4.31` production vs `v4.32` candidate quarantine, NotebookLM package & Enterprise REST client fallback, isolated MetaEditor compilation of `MultiScanner_v1.mq5`, and `incoming/` workflow gates (blocking failed compile, blocking unverified runtime approval, backup + single-product promotion).
3. **Observed Runtime vs Remaining Untested Interactive Checks:**
   - **Verified Loaded on Live Logs:** `LPH_Canonical_ProbabilitySuite_MT4_v4_31`, `LPH_Canonical_ProbabilitySuite_MT5_v4_31` (`20261107.log` alert check), and MT4 active tools in `50CA3...` terminal logs (`2026-10-29` – `2026-11-12`).
   - **Still Requires Interactive Chart Testing:** `MT5 v4.32 UI Candidate` compact HUD layout, interactive MT5 visual checks on `MacroTechnical_MultiScanner_v1.ex5`, `Fade_Context_v1.20.ex5`, `Institutional_Zones_MT5_v1.20_FINAL.ex5`, and Strategy Tester / Demo review for active-execution EAs (`ComputationalHedgeGuard v1.00.2_RC`, `TradeManager_Panel`, `Weekend_Open_Pending`).

---

## 4. `incoming/` Release Workflow, Approval Gate & GitHub Actions Architecture

Local file drops on your Windows workstation do **not** trigger GitHub Actions automatically until committed and pushed. Instead:

1. **Local Windows Staging (`incoming/`):** Drop updated `.mq4`/`.mq5`/`.mqh`/`.set` files under `incoming/<product-id>/` (or flat in `incoming/`) and run:
   ```powershell
   .\scripts\run_incoming_release.ps1
   ```
   (Or run `.\scripts\watch_incoming.ps1` as a local watcher daemon.)  
   This identifies the product, checks versions & downgrades, verifies `#include` headers, validates `.set` presets, compiles in an isolated MetaEditor sandbox, stages an updated ZIP + per-tool Docs + NotebookLM package under `staging/<product-id>/`, and writes `staging/<product-id>/RELEASE_REPORT.md` — leaving production `files/` and `tools.json` **untouched**.
2. **Explicit Approval Gate (`approve`):** After inspecting the release report and running a chart test:
   ```powershell
   python -m pipeline.release_workflow approve --product <product-id> --approved-by "<your-name>" --runtime-verified "<chart test details>"
   ```
   Refuses promotion unless compilation, dependency resolution, preset validation, version check, and `--runtime-verified` all pass. On approval, backs up existing files to `backups/<timestamp>_<product-id>/`, promotes ONLY `<product-id>` into `files/`, `tools.json`, `docs/`, and `notebooklm_packages/`, and archives processed `incoming/` files to `incoming/_processed/`.
3. **End-to-End Test Completed:** Executed live using `LPH_MacroTechnical_MultiScanner_v1.mq5` (`incoming/ -> run_incoming_release.ps1 -> MetaEditor64 0 errors/0 warnings -> 5/5 presets matched -> approval refusal on missing attestation -> approve promotion + backup snapshot + clean _processed archival`; see [staging/lph-macro-technical-multiscanner/RELEASE_REPORT.md](../staging/lph-macro-technical-multiscanner/RELEASE_REPORT.md)).
4. **GitHub Actions (`.github/workflows/lph-tools-release-pipeline.yml`):** Runs `unittest` (including candidate isolation checks), docs/NotebookLM regeneration, and artifact upload on push/PR to `main`, plus an optional `workflow_dispatch` job targeting a self-hosted Windows runner.

---

## 5. Exact Deployment Command (Awaiting Your Approval)

**Nothing has been pushed to `main`.** When ready to publish validated releases:

```powershell
git add .github assets candidates docs files incoming notebooklm_packages pipeline scripts src staging tests "MT5 Indicators.zip" "MT5 EAs.zip" tools.json download.html godaddy-embed.html README.md
git commit -m "feat(release-pipeline): fix MT5 MultiScanner compile, quarantine v4.32, add incoming release workflow and approval gate"
git push origin main
```
