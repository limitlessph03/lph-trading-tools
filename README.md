# LPH Trading Tools Repository

Official file and metadata repository for the Limitless PH Member Trading Tools portal ([https://limitlessphtraining.com/trading-tools](https://limitlessphtraining.com/trading-tools)).

The production-ready GoDaddy widget is maintained in `godaddy-embed.html`. It uses top-level navigation for the branded download handoff, separates MT4 and MT5, supports featured solo cards, and displays unpublished platform versions as Coming soon.

---

## 🚀 How to Add or Update Tools on Your Website

Your website automatically reads the `tools.json` file in this repository.

### 1. Updating an Existing Tool
1. If you have an updated `.zip` file, go to **Releases** → **Create a new release** (e.g. `v1.1.0`), and attach your new `.zip` file.
2. Edit `tools.json` in this repository:
   - Update `"version"` (e.g. `"v2.5"`)
   - Update `"fileSize"` (e.g. `"ZIP • 15.2 MB"`)
   - Update `"updated"` (e.g. `"Aug 2026"`)
   - Keep `"downloadUrl"` as the branded page URL using that tool's stable ID.
   - Update `"fileUrl"` to your new release asset link.
3. Commit your changes. **Your website updates automatically within minutes!**

### 2. Adding a New Tool
Add a new object inside `tools.json`:

```json
{
  "id": "new-indicator-name",
  "name": "LPH New Indicator Name",
  "category": "indicators",
  "categoryLabel": "Indicators",
  "tagColor": "cyan",
  "version": "v1.0",
  "fileSize": "ZIP • 3.5 MB",
  "updated": "Aug 2026",
  "downloadUrl": "https://limitlessph03.github.io/lph-trading-tools/download.html?tool=new-indicator-name",
  "fileUrl": "https://github.com/limitlessph03/lph-trading-tools/releases/download/v1.0.0/Your_File.zip",
  "description": "Brief description of the tool."
}
```

### 3. Categories & Colors
* **Categories**: `featured`, `indicators`, `templates`, `suite`, `utilities`, `mt5`
* **Tag Colors**: `gold`, `cyan`, `blue`, `green`, `red`, `purple`

Use `featured: true` only for individually branded flagship indicators. Keep supporting resources grouped. Do not describe analysis dashboards or risk utilities as automated trading.

The GoDaddy portal must use `downloadUrl`. The branded page resolves the selected registry item and exposes `fileUrl` only after a manual second click; it never auto-redirects or accepts an arbitrary URL parameter.


---

## Automated Documentation & NotebookLM Content Pipeline (`pipeline/`)

Every tool package, installation guide, and NotebookLM tutorial source is generated directly from repository `.mq4`/`.mq5` source code, `.set` presets, `.tpl` chart templates, and verified MetaTrader screenshots.

### Commands

```bash
# Regenerate verified evidence JSONs, Markdown docs, and NotebookLM tutorial packages
python -m pipeline.build_all

# Rebuild downloadable ZIPs from local active MT4/MT5 builds and refresh tools.json sizes/versions
python -m pipeline.build_all --repack

# Check official Google Cloud Gemini Notebook Enterprise REST API (`v1alpha`) prerequisites
python -m pipeline.build_all --check-api

# Upload a generated package via official API (falls back gracefully to downloadable ZIP + prompt)
python -m pipeline.build_all --upload-notebooklm --tool-id lph-trendfib-volume-confluence
```

### Incoming Release & Approval Gate Workflow (Windows Local Runner + GitHub Actions)

Local file changes inside `incoming/` do **not** trigger GitHub Actions automatically until committed and pushed to GitHub. Instead, the Windows release pipeline splits local build verification from cloud CI validation:

1. **Drop updated `.mq4`/`.mq5`/`.mqh`/`.set` files into `incoming/<product-id>/`** (or flat under `incoming/`).
2. **Run local Windows staging & verification** (or leave `.\scripts\watch_incoming.ps1` running):
   ```powershell
   .\scripts\run_incoming_release.ps1
   ```
   This identifies the product, validates `#include` dependencies and `.set` preset keys, compiles in an isolated MetaEditor sandbox, builds a **staged** ZIP (`staging/<product-id>/`), regenerates staged docs and NotebookLM materials, and writes `staging/<product-id>/RELEASE_REPORT.md` — leaving production `files/` and `tools.json` untouched.
3. **Explicit approval gate (after runtime chart testing):**
   ```powershell
   python -m pipeline.release_workflow approve --product <product-id> --approved-by "<your-name>" --runtime-verified "<chart test summary>"
   ```
   Approving backs up the existing working archive into `backups/`, promotes the staged ZIP -> `files/`, updates only that product's `tools.json` entry, docs, and NotebookLM package, archives `incoming/` files to `incoming/_processed/`, and outputs exact `git push origin main` commands (never auto-deploying).
4. **Candidate Quarantine (`candidates/`):** Unverified candidate builds (such as `LPH_Canonical_ProbabilitySuite_MT5_v4_32_UI_CANDIDATE`) remain separate under `candidates/` while production ships verified `v4.31`.
5. **GitHub Actions CI (`.github/workflows/lph-tools-release-pipeline.yml`):** Automatically runs `unittest` verification (including candidate isolation checks), docs/NotebookLM generation, and artifact upload on push/PR to `main` (plus an optional `workflow_dispatch` job for a registered `self-hosted` Windows MetaEditor runner).

### NotebookLM Tutorial Video Publishing Workflow (`video_incoming/`)

1. **Drop an exported MP4** into `video_incoming/<product-id>/` (e.g., `video_incoming/lph-institutional-zones/LPH_Institutional_Zones_v1.mp4`). Raw MP4s are excluded from Git via `.gitignore`.
2. **Stage & validate locally:**
   ```powershell
   .\scripts\run_incoming_release.ps1 -Only video
   ```
   This validates MP4 container/streams/duration/resolution/size via `ffmpeg`, extracts the sharpest 16:9 poster thumbnail, checks content hashes against Firebase Storage (`lph-quant-engine-staging.firebasestorage.app`) to skip duplicates, prepares `staging/<product-id>/video/tools.preview.json`, and writes `staging/<product-id>/video/VIDEO_RELEASE_REPORT.md` — leaving production `tools.json` untouched.
3. **Preview the Watch Tutorial UI locally before publishing:**
   ```powershell
   python -m http.server 8765
   # Open http://127.0.0.1:8765/download.html?tool=<product-id>&preview=staged
   ```
4. **Approve & publish after preview check:**
   ```powershell
   python -m pipeline.video_workflow approve --product <product-id> --approved-by "<your-name>" --note "<preview verified>"
   ```
   Uploads video + poster to versioned Firebase Storage paths (`tool_tutorials/<product-id>/<version>/<sha12>_...`), verifies HTTP byte-range playback before updating `tools.json` (never breaking links on failure), backs up prior state to `backups/`, regenerates per-tool docs, and archives processed files to `video_incoming/_processed/`. Pass `--deploy-git` only when ready to commit & push `tools.json` and `docs/`.

### Folder Structure

- `assets/brand/` & `assets/screenshots/<tool-id>/` — Curated authentic MetaTrader screenshots and official Limitless PH logo assets.
- `docs/guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md` — Universal MT4 & MT5 installation, `Include/`, `WebRequest`, `.set`, and `.tpl` setup guide.
- `docs/tools/<tool-id>.md` & `docs/generated/<tool-id>.evidence.json` — Verified per-tool documentation and machine-readable MQL evidence.
- `notebooklm_packages/<tool-id>/` — Beginner-optimized NotebookLM Markdown source, 16:9 illustrated dark-navy PDF with embedded screenshots, raw PNG/JPG screenshots, separate Video Overview steering prompt (`02_video_overview_steering_prompt.txt`), and a ready-to-download `<tool-id>_notebooklm_package.zip`.

### Official Gemini Notebook Enterprise API & MCP Status

- **Official REST API (`discoveryengine.googleapis.com/v1alpha`):** Supports programmatic notebook creation (`notebooks.create`), source ingestion (`sources:batchCreate`, `sources:uploadFile`), and Audio Overview creation (`audioOverviews`) when Google Cloud `discoveryengine.googleapis.com` + Gemini Notebook Enterprise licensing (`roles/discoveryengine.notebookLmUser`) are active.
- **Video Overviews & MCP:** No official Google Cloud Video Overview API endpoint or official first-party Google NotebookLM MCP server exists. Rather than relying on fragile unofficial browser automation, the pipeline prepares self-contained source packages and tailored Video Overview steering prompts ready for one-paste studio production (plus automated Enterprise API source upload whenever licensed).
