# Producing the NotebookLM Video Overview: LPH Auto TrendFib + Volume Confluence

## Option A — Recommended Beginner-Friendly Upload (Fastest)
1. Open [NotebookLM](https://notebooklm.google.com/) and create notebook: `LPH Tutorial - LPH Auto TrendFib + Volume Confluence`.
2. Upload `01_source_lph-trendfib-volume-confluence_illustrated.pdf` + `01_source_lph-trendfib-volume-confluence.md` (plus `install_quickstart.md` if you want deep setup Q&A).
3. Optionally also upload raw images inside `screenshots/` for zoomed panel narration.
4. Open **Studio -> Video Overview -> Customize** and paste the entire prompt in `02_video_overview_steering_prompt.txt`.

## Option B — Official Enterprise API Source Sync
Run `python -m pipeline.build_all --upload-notebooklm --tool-id lph-trendfib-volume-confluence` once Google Cloud `discoveryengine.googleapis.com` + Gemini Notebook Enterprise licensing are enabled on your GCP project.
