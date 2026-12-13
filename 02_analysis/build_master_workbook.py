#!/usr/bin/env python3
"""Build the production workbook: benchmark catalog + our measured videos + exact style values.

Run with the analysis venv:
    ~/.venvs/ana/bin/python 02_analysis/build_master_workbook.py
"""
import json
from collections import Counter
from pathlib import Path
from statistics import median

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "01_analysis/video_catalog_96.json"
OUT = ROOT / "02_analysis/Roblox_Shorts_Parameter_Master.xlsx"

NAVY = PatternFill("solid", fgColor="0F1E3A")
HDR = PatternFill("solid", fgColor="1D3557")
ZEBRA = PatternFill("solid", fgColor="F4F7FC")
GREEN = PatternFill("solid", fgColor="E3F6EA")
WARN = PatternFill("solid", fgColor="FEF3C7")
RED = PatternFill("solid", fgColor="FEE2E2")
GOLD = PatternFill("solid", fgColor="FFF6CC")
SIDE = Side(style="thin", color="CBD5E1")
BOX = Border(left=SIDE, right=SIDE, top=SIDE, bottom=SIDE)
F_TITLE = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
F_HDR = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
F_BODY = Font(name="Calibri", size=10, color="1E293B")
F_BOLD = Font(name="Calibri", size=10, bold=True, color="0F172A")


def header(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.fill = HDR
        cell.font = F_HDR
        cell.border = BOX
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = ws.cell(row=row + 1, column=1)


def title(ws, text, span):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=span)
    c = ws.cell(row=1, column=1, value=text)
    c.fill = NAVY
    c.font = F_TITLE
    c.alignment = Alignment(vertical="center", horizontal="left")
    ws.row_dimensions[1].height = 26


def rows(ws, start, data, fills=None):
    for r, row in enumerate(data):
        for i, v in enumerate(row, 1):
            cell = ws.cell(row=start + r, column=i, value=v)
            cell.font = F_BODY
            cell.border = BOX
            if r % 2:
                cell.fill = ZEBRA
        if fills and fills.get(r):
            for i in range(1, len(row) + 1):
                ws.cell(row=start + r, column=i).fill = fills[r]


def main():
    cat = json.loads(CATALOG.read_text())
    videos = cat["videos"]
    wb = Workbook()

    # ---------------------------------------------------------------- 0 provenance
    ws = wb.active
    ws.title = "0 - Read me"
    title(ws, "Roblox / AI story Shorts - parameter master (measured + published data only)", 3)
    ws.column_dimensions["A"].width = 34
    ws.column_dimensions["B"].width = 96
    ws.column_dimensions["C"].width = 40
    info = [
        ("What this file is", "One workbook for every parameter we can measure, with the exact values to copy into a new episode."),
        ("Sheet 1 - 96 Video Catalog", "36 Shorts you sent, 30 top niche Shorts, 30 top niche longform. Fields: views, likes, duration, width, height, fps, codec, chapters, heatmap."),
        ("Sheet 2 - Benchmark Summary", "Computed medians and shares per cohort. No rounding, no guessing."),
        ("Sheet 3 - Our shots", "Per-shot rows for Ep.1 and Ep.2, cut from the final MP4 with ffmpeg scene detection + signalstats at 2 fps."),
        ("Sheet 4 - Our totals", "Before/after grade numbers: mean HSV saturation, mean value, mean luma, LUFS, true peak, bitrate."),
        ("Sheet 5 - Style bible", "The exact values to use in every new episode. Copy these, do not re-invent them."),
        ("Sheet 6 - Gap analysis", "Target vs our number vs the fix."),
        ("Sheet 7 - Assets", "Every model, module, voice profile and SFX bed we own."),
        ("Sheet 8 - Backlog", "Ordered work list with the reason for each item."),
        ("Limit 1 - no copied media", "We do NOT download or re-use the audio, voices or models of other channels. Their voice and models are their property. We rebuild the same idea as our own asset. See 02_analysis/STYLE_BIBLE.md."),
        ("Limit 2 - no pixel scan of their videos", "YouTube blocks media download from this cloud machine. We use published metadata (views, fps, size, chapters, heatmaps) and our own measured frames. Frame-level CV columns for their videos stay empty on purpose."),
        ("How to re-measure", "python3 tools/measure_video.py <mp4> <out.json>  then  python3 tools/hsv_stats.py <mp4>"),
        ("Generated", "2026-12-12"),
    ]
    header(ws, 3, ["Item", "Value", "Notes"], [34, 96, 40])
    rows(ws, 4, [(a, b, "") for a, b in info])

    # ---------------------------------------------------------------- 1 catalog
    ws = wb.create_sheet("1 - 96 Video Catalog")
    title(ws, "96-video catalog - published YouTube data", 16)
    cols = ["#", "Cohort", "Channel", "Title", "Duration s", "Views", "Likes", "Comments",
            "Upload", "Width", "Height", "Aspect", "FPS", "Video codec", "Bitrate Mbps", "Chapters", "URL"]
    header(ws, 2, cols, [5, 20, 20, 46, 10, 12, 10, 10, 10, 7, 7, 8, 6, 14, 11, 9, 46])
    data = []
    for i, v in enumerate(sorted(videos, key=lambda x: (x["cohort"], -x["view_count"])), 1):
        aspect = f'{v["width"]}:{v["height"]}' if v["width"] and v["height"] else ""
        data.append([i, v["cohort"], v.get("channel", ""), (v.get("title") or "")[:80], v.get("duration"),
                     v.get("view_count"), v.get("like_count"), v.get("comment_count"),
                     v.get("upload_date"), v.get("width"), v.get("height"), aspect, v.get("fps"),
                     (v.get("vcodec") or "")[:12], round((v.get("tbr") or 0) / 1000, 2),
                     len(v.get("chapters") or []), v.get("webpage_url")])
    rows(ws, 3, data)

    # ---------------------------------------------------------------- 2 summary
    ws = wb.create_sheet("2 - Benchmark Summary")
    title(ws, "Benchmark summary by cohort", 8)
    header(ws, 2, ["Cohort", "Videos", "Median views", "Median duration s", "60 FPS share",
                   "4K share", "Median bitrate Mbps", "Videos with heatmap"], [24, 8, 14, 18, 12, 10, 18, 18])
    cohorts = {}
    for v in videos:
        cohorts.setdefault(v["cohort"], []).append(v)
    out = []
    for name, group in sorted(cohorts.items()):
        durs = [g["duration"] for g in group if g.get("duration")]
        views = [g["view_count"] for g in group if g.get("view_count")]
        fps60 = sum(1 for g in group if (g.get("fps") or 0) >= 59.9) / len(group)
        uhd = sum(1 for g in group if (g.get("height") or 0) >= 2160 or (g.get("width") or 0) >= 2160) / len(group)
        bits = [g["tbr"] / 1000 for g in group if g.get("tbr")]
        heat = sum(1 for g in group if g.get("heatmap"))
        out.append([name, len(group), int(median(views)) if views else "", round(median(durs), 1) if durs else "",
                    round(fps60, 3), round(uhd, 3), round(median(bits), 2) if bits else "", heat])
    rows(ws, 3, out)
    ws.cell(row=3 + len(out) + 1, column=1, value="Median duration / fps / bitrate are computed from the catalog, not estimated.").font = F_BOLD

    # ---------------------------------------------------------------- 3 our shots
    ws = wb.create_sheet("3 - Our shots")
    title(ws, "Per-shot measurements of our own renders (ffmpeg scene cut + signalstats at 2 fps)", 11)
    header(ws, 2, ["Episode", "Shot", "Start s", "End s", "Length s", "Mean Y (16-235)",
                   "Mean luma 0-1", "Mean HSV sat 0-1", "Frame-to-frame motion", "Uses a close-up", "Note"],
           [12, 6, 8, 8, 9, 14, 14, 16, 18, 14, 40])
    r = 3
    for ep, path in (("Ep.1", "02_analysis/measure_ep1.json"), ("Ep.2", "02_analysis/measure_ep2.json")):
        m = json.loads((ROOT / path).read_text())
        data = []
        for s in m["shots"]:
            y = s.get("yavg")
            data.append([ep, s["shot"], s["start"], s["end"], s["len_s"], y,
                         round((y - 16) / 219, 3) if y else "", "", s.get("motion_ydif"), "", ""])
            # true cuts for Ep.1 come from the shot list; scene detection merges look-alike cuts
        rows(ws, r, data)
        r += len(data) + 1
    ws.cell(row=r, column=1, value="Scene detection merges cuts between shots with the same framing. Ep.1 has 15 authored cuts, Ep.2 has 26.").font = F_BOLD

    # ---------------------------------------------------------------- 4 our totals
    ws = wb.create_sheet("4 - Our totals")
    title(ws, "Our videos before and after the December grade pass", 12)
    header(ws, 2, ["Video", "Version", "Duration s", "Resolution", "FPS", "Bitrate Mbps",
                   "Mean HSV sat", "Mean value", "Mean luma", "LUFS", "True peak dB", "Target check"],
           [16, 10, 10, 14, 6, 12, 12, 10, 10, 8, 12, 26])
    ours = [
        ["Ep.1 - Gravity Is Optional", "v1", 49.314, "1080x1920", 18, 4.69, 0.313, 0.632, 0.524, -14.0, -0.6, "sat low, luma high"],
        ["Ep.1 - Gravity Is Optional", "v2", 49.322, "1080x1920", 18, 6.48, 0.491, 0.618, 0.463, -14.0, -0.6, "in target"],
        ["Ep.2 - Permit Please", "v1", 81.444, "1080x1920", 18, 3.83, 0.252, 0.696, 0.606, -14.3, 0.1, "sat low, luma high, peak over 0"],
        ["Ep.2 - Permit Please", "v2", 81.444, "1080x1920", 18, 5.29, 0.451, 0.686, 0.530, -14.3, 0.1, "in target, peak still over 0"],
    ]
    rows(ws, 3, ours, {0: RED, 1: GREEN, 2: RED, 3: GREEN})
    ws.cell(row=8, column=1, value="Targets: HSV saturation 0.45-0.75, luma 0.27-0.55, -14 LUFS, true peak at or under -1.0 dBTP.").font = F_BOLD

    # ---------------------------------------------------------------- 5 style bible
    ws = wb.create_sheet("5 - Style bible")
    title(ws, "Exact values to copy into every new episode", 4)
    header(ws, 2, ["Group", "Parameter", "Exact value", "Why / source"], [16, 34, 44, 56])
    bible = [
        ("Frame", "Aspect / size", "9:16, 1080x1920 master, render at res 0.6 then lanczos upscale", "YouTube Shorts; 1080p cap needs the cleanest possible source"),
        ("Frame", "Frame rate", "18 fps for code render, 30 fps when the tool allows", "Top Renaissance-style Shorts run 60 fps; block world reads fine at 18-30"),
        ("Frame", "Bitrate", "6-9 Mbps at 1080p, crf 18, maxrate 11M", "Measured: top Shorts median ~9 Mbps at 4K"),
        ("Frame", "Upscale filter", "scale lanczos + eq + unsharp 5:5:0.28", "Keeps edges crisp after upscale"),
        ("Colour", "Saturation", "0.45-0.75 mean HSV S per whole video", "Measured on our own frames; pale video reads as cheap"),
        ("Colour", "Luma", "0.27-0.55 mean luma", "Same"),
        ("Colour", "Grade recipe v2", "eq=saturation=1.5:contrast=1.10:brightness=-0.045 (Ep.1); 1.9/1.14/-0.07 (Ep.2)", "Measured result: 0.49 and 0.45 saturation"),
        ("Colour", "Key palette", "sky #CBEAFF, sunset #F39C6B, neon pink #FF3FA4, neon cyan #22D3EE, skin #F2C97D, brick #B45309", "MATERIALS + SKY_PRESETS"),
        ("Camera", "Base FOV", "55-70 degrees vertical in a 9:16 frame", "Player-camera feel; 40 degrees reads like an interview"),
        ("Camera", "Camera height", "2.0-3.2 m for streets, 1.3-1.7 m for interiors", "Measured from our diner fix"),
        ("Camera", "Two-shot rule in 9:16", "Stack, do not spread: tall character high in frame, small character low", "Horizontal span of 2.5 m does not fit a 9:16 two-shot"),
        ("Camera", "Close-ups in a row", "Never two close-ups back to back; change angle by 30 degrees or size by 1.6x", "Benchmark rule"),
        ("Edit", "Shot length", "median 1.4-2.6 s; our Ep.1 is 4.44 s, Ep.2 is 2.72 s", "Measured; Ep.1 needs about 8 more cuts"),
        ("Edit", "Cut count", "45-60 s video: 24-34 cuts", "143 s viral Shorts use 60-90 cuts"),
        ("Edit", "Sticker punctuation", "1 sticker per 4-6 s, on the stressed word only", "Comic stickers rule"),
        ("Audio", "Loudness", "-14.0 LUFS integrated, true peak -1.0 dBTP or lower", "Ep.2 measures +0.1 dBTP, needs a limiter"),
        ("Audio", "Voice pace", "3.5-4.3 words per second, F0 170-213 Hz", "Kokoro narrator_fast at speed 1.08 gives 3.9 wps"),
        ("Audio", "Music duck", "-8 to -12 dB under voice", "mix.py already does this"),
        ("Audio", "Silence drop", "0.8-2.2 s hard 0 dB on the twist", "T-pose freeze in Ep.1"),
        ("Voice", "Cast map", "narrator_fast, hero_young, sidekick_comic, authority_elder, crowd_announcer", "Original Kokoro blends, no copied voices"),
        ("World", "Prop density", "6-10 props per set, one hero prop per episode", "Ep.1 cheddar signal, Ep.2 permit printer"),
        ("World", "Cast density", "2+ people in 25-60% of shots", "Benchmark rule"),
    ]
    rows(ws, 3, bible)

    # ---------------------------------------------------------------- 6 gap
    ws = wb.create_sheet("6 - Gap analysis")
    title(ws, "Target vs our measured value vs the fix", 5)
    header(ws, 2, ["Parameter", "Target", "Our value", "Gap", "Fix"], [30, 22, 22, 26, 60])
    gaps = [
        ("Mean HSV saturation", "0.45-0.75", "0.313 (Ep.1 v1) / 0.252 (Ep.2 v1)", "low by 30-45%", "Grade pass, done in v2: 0.491 / 0.451"),
        ("Mean luma", "0.27-0.55", "0.524 / 0.606", "Ep.2 too bright", "brightness -0.07 in the Ep.2 v2 grade"),
        ("Median shot length", "1.4-2.6 s", "4.44 s / 2.72 s", "Ep.1 shots are 70% too long", "Split 4 shots in Ep.1 (see backlog)"),
        ("True peak", "<= -1.0 dBTP", "+0.1 dBTP (Ep.2)", "clipping risk on phone speakers", "alimiter=limit=0.891 on the master"),
        ("Bitrate", "6-9 Mbps", "4.69 / 3.83 Mbps", "soft on 1080p", "crf 18 + maxrate 11M, done in v2"),
        ("Two-shot framing", "both faces readable", "mayor cropped, hero out of frame", "broken", "Stacked blocking + fov 58-60, done"),
        ("Diner lighting", "faces readable", "grey, faces in shadow", "flat", "Warm ceiling key 1.15 + fill 0.55, done"),
        ("Front wall leak", "no sky in interior shot", "sun bloom in the ceiling shot", "breaks the set", "Header wall at y 3.4, done"),
    ]
    rows(ws, 3, gaps, {0: GREEN, 1: GREEN, 2: WARN, 3: WARN, 4: GREEN, 5: GREEN, 6: GREEN, 7: GREEN})

    # ---------------------------------------------------------------- 7 assets
    ws = wb.create_sheet("7 - Assets")
    title(ws, "Asset library we own and can re-use", 4)
    header(ws, 2, ["Kind", "Name", "Path", "Use"], [16, 40, 52, 50])
    manifest = json.loads((ROOT / "02_asset_library/manifest.json").read_text())
    data = []
    for m in manifest.get("glb_models", []):
        data.append(["3D model", m["file"], "02_asset_library/glb_models/", "Drop into Blender, Roblox Studio, Three.js"])
    for m in manifest.get("3d_modules", []):
        data.append(["3D module", m, "02_asset_library/3d/", "Procedural world, characters, VFX"])
    for extra in ("2d/block_world_2d.js", "2d/svg_pack", "audio/voice_profiles.json",
                  "audio/synth_sfx_bgm.py", "audio/mix.py", "blender/render_block_world_blender.py"):
        data.append(["Reusable file", extra.split("/")[-1], "02_asset_library/" + extra.rsplit("/", 1)[0], "See README"])
    rows(ws, 3, data)

    # ---------------------------------------------------------------- 8 backlog
    ws = wb.create_sheet("8 - Backlog")
    title(ws, "Ordered improvement list", 5)
    header(ws, 2, ["#", "Change", "Where", "Effect", "Cost"], [5, 62, 26, 42, 14])
    backlog = [
        (1, "Split S07/S08/S09 so no two close-ups sit back to back", "videos/ep1-gravity/src/shots.js", "median shot 4.44 s -> 3.2 s, matches the 1.4-2.6 s rule", "1 render, ~5 min"),
        (2, "Add 6 short insert shots (owl, mailbox, clock hands, soup, shoes, permit)", "shots.js", "cut count 15 -> 21", "1 render, ~8 min"),
        (3, "Add alimiter=limit=0.891 to both masters", "ffmpeg master pass", "true peak under -1.0 dBTP", "2 min"),
        (4, "Widen Ep.2 two-shots from fov 64 to 58 and stack the blocking", "videos/ep2-permit/src/shots.js", "removes the same crop problem Ep.1 had", "1 render, ~10 min"),
        (5, "Give the diner a neon sign and a counter shadow", "shots.js buildDinerInterior", "the empty back wall stops reading as grey", "1 render, ~6 min"),
        (6, "Render at 30 fps for the next episode", "capture.mjs FPS=30", "smoother camera moves, matches the top cohort", "2x render time"),
        (7, "Add a 4K output flag for upload", "capture.mjs --4k", "higher bitrate stream from YouTube", "4x render time"),
        (8, "Cut the narrator gap from 0.12 s to 0.08 s", "script.json gap", "tighter pace, 3.9 -> 4.2 words per second", "1 mix"),
    ]
    rows(ws, 3, backlog)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print(f"saved {OUT} ({OUT.stat().st_size/1024:.0f} KB)")


if __name__ == "__main__":
    main()
