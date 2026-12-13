# 02 — Analysis, parameters and style rules

This folder holds the numbers we use before we render.

| File | What it is |
|---|---|
| `Roblox_Shorts_Parameter_Master.xlsx` | 9 sheets: read-me, 96-video catalog, benchmark summary, our per-shot rows, our before/after totals, style bible, gap analysis, asset list, backlog. |
| `STYLE_BIBLE.md` | The exact values to copy into a new episode. Camera, colour grade, shot length, audio, palette. |
| `measure_ep1.json`, `measure_ep2.json` | Raw output of the measuring script: cuts, per-shot luma and motion, loudness. |
| `build_master_workbook.py` | Rebuilds the spreadsheet. |

## Rebuild

```bash
python3 -m venv ~/.venvs/ana && ~/.venvs/ana/bin/pip install openpyxl
~/.venvs/ana/bin/python 02_analysis/build_master_workbook.py
```

## Re-measure a video (ours or a reference you downloaded yourself)

```bash
python3 tools/measure_video.py <video.mp4> 02_analysis/measure_<name>.json
python3 tools/hsv_stats.py <video.mp4>
```

`measure_video.py` gives: resolution, fps, bitrate, cut times, per-shot length, mean luma,
mean saturation, motion, integrated LUFS and true peak. `hsv_stats.py` gives the 0–1
HSV saturation and luma that the style targets use.

## Data honesty

* The 96-video catalog is real published YouTube metadata (views, fps, size, chapters, heatmaps).
* Per-shot numbers exist only for videos whose files we hold (Ep. 1, Ep. 2).
* We do not download, re-use or re-upload another channel's media, voice or models.
