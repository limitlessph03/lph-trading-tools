# `incoming/` Release Drop Zone

Drop updated `.mq4`, `.mq5`, `.mqh`, `.set`, `.tpl`, or release doc files here, then run the Windows staging workflow. Production archives (`files/`), `tools.json`, docs, and NotebookLM packages stay **untouched** until every gate passes and you explicitly approve promotion.

## How to Drop Files

- **Recommended (explicit product folder):**
  Place files under `incoming/<product-id>/` — for example:
  - `incoming/lph-macro-technical-multiscanner/LPH_MacroTechnical_MultiScanner_v1.mq5`
  - `incoming/lph-extension-probability-map/LPH_Canonical_ProbabilitySuite_MT5_v4_32_UI_CANDIDATE.mq5`
  - `incoming/lph-trendfib-volume-confluence/LPH_Auto_TrendFib_Volume_Confluence_v1.mq5`
- **Flat drop (`incoming/*.mq5` etc.):**
  Also supported for known stems; files are matched to a product ID automatically.

## 3-Step Release Lifecycle

1. **Stage & Verify locally on Windows:**
   ```powershell
   .\scripts\run_incoming_release.ps1
   ```
   This identifies the product, checks version deltas (flagging downgrades), verifies `#include` dependencies against existing verified headers, validates `.set` preset keys, compiles inside an isolated MetaEditor sandbox, builds a **staged** ZIP (`staging/<product-id>/`), regenerates staged docs + NotebookLM materials, and writes `staging/<product-id>/RELEASE_REPORT.md` + `staging/LATEST_RELEASE_REPORT.md`.

2. **Review Exceptions & Test Runtime on a Chart:**
   Attach the compiled binary from `staging/<product-id>/artifacts/` onto an MT4/MT5 demo chart (never enable live auto-trading).

3. **Approve & Promote (still local until you push):**
   ```powershell
   python -m pipeline.release_workflow approve `
     --product <product-id> `
     --approved-by "<your-name>" `
     --runtime-verified "MT5 build <num> XAUUSD H1 loaded, 0 Journal errors"
   ```
   Approving backs up the existing working archive into `backups/`, promotes the staged ZIP to `files/`, updates `tools.json` + docs + NotebookLM packages ONLY for `<product-id>`, archives incoming files into `incoming/_processed/`, and prints exact `git` publish commands.
