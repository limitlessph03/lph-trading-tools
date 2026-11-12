# Producing the NotebookLM Video Overview: LPH MT4 Complete Suite (Indicators, EAs, Presets & Templates)

## Option A — Recommended Beginner-Friendly Upload (Fastest)
1. Open [NotebookLM](https://notebooklm.google.com/) and create notebook: `LPH Tutorial - LPH MT4 Complete Suite (Indicators, EAs, Presets & Templates)`.
2. Upload `01_source_lph-mt4-complete-suite_illustrated.pdf` + `01_source_lph-mt4-complete-suite.md` (plus `install_quickstart.md` if you want deep setup Q&A).
3. Optionally also upload raw images inside `screenshots/` for zoomed panel narration.
4. Open **Studio -> Video Overview -> Customize** and paste the entire prompt in `02_video_overview_steering_prompt.txt`.

## Option B — Official Enterprise API Source Sync
Run `python -m pipeline.build_all --upload-notebooklm --tool-id lph-mt4-complete-suite` once Google Cloud `discoveryengine.googleapis.com` + Gemini Notebook Enterprise licensing are enabled on your GCP project.
