# Roblox & AI-Story Animation Studio Kit (96-Video Benchmark + Reusable 3D/2D/Audio Library + Upgraded Skills)

A complete, sorted, data-driven production studio built from analyzing **96 viral Roblox / "In This Town" / "In This World" animated videos** (**370,065,739 combined views** across 36 user-provided Shorts, Top 30 Niche Shorts, and Top 30 Niche Longform videos).

## Repository Structure

Repository: `https://github.com/harshgamer84-byte/skill-set`

This repository is the working copy of the skill set. The original `roblox-story-animation-kit` repository is unchanged.

```
skill-set/
├── README.md
├── tools/                                     # Measuring and re-render scripts
│   ├── measure_video.py                       # Cuts, per-shot luma, motion, LUFS, true peak
│   ├── hsv_stats.py                           # Mean HSV saturation and luma on the 0-1 scale
│   └── rerender_diner.sh                      # Re-render one section and re-join it
├── 01_analysis/
│   ├── Roblox_AI_Story_Master_Analysis.xlsx   # 10-tab formatted Excel workbook (live formulas, 96 videos, 43 heatmaps, 243 chapters)
│   ├── ANALYSIS_REPORT.md                     # Executive findings, exact parameters & local CV scan guide
│   ├── video_catalog_96.json                  # Raw verified metadata for all 96 videos
│   ├── research/
│   │   └── internet_best_practices_2026.md    # 2026 YouTube algorithm, lighting, Kokoro multi-voice & retention research
│   └── scripts/
│       ├── discover_96.py                     # Reproducible 96-video discovery script
│       ├── analyze_videos.py                  # Full CV/audio/subtitle frame scanner (run locally with --cookies-from-browser chrome)
│       └── build_excel.py                     # 10-tab Excel workbook generator
├── 02_analysis/                               # Our own measured numbers and the style bible
│   ├── Roblox_Shorts_Parameter_Master.xlsx    # 9 sheets: catalog, benchmarks, our shots, style bible, backlog
│   ├── STYLE_BIBLE.md                         # Exact values to copy into a new episode
│   ├── README.md                              # How to rebuild and re-measure
│   ├── build_master_workbook.py               # Rebuilds the spreadsheet
│   └── measure_ep1.json, measure_ep2.json     # Raw measured output
├── 02_asset_library/
│   ├── README.md                              # Full asset usage guide
│   ├── manifest.json                          # Complete indexed asset manifest
│   ├── 3d/                                    # 6 modular Three.js ES libraries + Node GLB exporter
│   │   ├── materials.js                       # 16 procedural PBR materials (Roblox studs, wood, brick, stone, asphalt, neon, etc.)
│   │   ├── skies_and_lighting.js              # GLSL SkyDome + animated clouds + stars + 10 mood/lighting presets
│   │   ├── characters.js                      # Riggable R6/R15 BlockCharacter (10 presets, 16 canvas faces, 14 animations)
│   │   ├── environments.js                    # Houses, working Clock Tower, Streets, Trees, Ground/Mountains, Full Town, Chess Arena, Stone Well
│   │   ├── weapons_and_props.js               # 16 procedural weapons & viral story props
│   │   ├── vfx_and_camera.js                  # 7 procedural 3D VFX + 6 viral camera rigs
│   │   └── export_glb.mjs                     # Standalone binary .glb exporter
│   ├── glb_models/                            # 20 exported standalone binary .glb 3D models (Blender/Roblox/Unity/Three.js ready)
│   ├── 2d/                                    # Procedural 2D Canvas engine + 10 standalone .svg assets
│   └── audio/                                 # 9 multi-character Kokoro+DSP voice profiles, 40+ SFX, 6 BGM beds + 12 WAV previews
├── 03_skills_upgraded/                        # Mirror of all upgraded production skills (also synced live in ~/.gemini/skills/)
│   ├── faceless-shorts/                       # NEW block-world 3D style (9:16 + 16:9, 60 FPS, --4k), multi-voice voice.py, 40+ SFX mix.py
│   ├── block-world-assets/                    # NEW standalone reusable asset-library skill
│   ├── ai-video-editor/                       # Upgraded with 2026 viral retention guide & 108s chapter act resets
│   └── stream-clips/                          # Upgraded with 180s extended Shorts mode, story-arc hooks & safe-zone cap_y=0.68
└── 04_interactive_demos/
    ├── block_world_studio.html                # Interactive 2D/2.5D Asset Explorer & Story Stage with live WebAudio SFX
    └── benchmark_dashboard_96.html            # Interactive 96-Video Benchmark & Retention Heatmap Dashboard
```

## Key Data-Driven Discoveries (100 Videos · 389.5M Views + MIT Frame-by-Frame Study)
1. **3-Minute Shorts Mini-Movie Format**: User 36 Shorts median = **170s** (141–180s); Top 30 Niche Shorts median = **164s** (121–179s).
2. **60 FPS Dominance**: **90.0%** of Top 30 Niche Shorts (27/30), **80.6%** of User 36 Shorts (29/36), and **63.3%** of Top 30 Longform (19/30) render at **60 FPS**.
3. **4K Bitrate Unlock**: **40.9%** of all 66 Shorts (27/66) upload at `2160×3840` to force YouTube's high-bitrate AV1/VP9 codec tier.
4. **Longform 108-Second Chapter Cadence**: Across **243 real chapters** in 22 top Longform videos, median chapter duration is **108.0s** (mean 118.6s), with post-hook rewatch peaking at **45.5%** into the video (median intensity `0.984`).
5. **Shorts Twist Rewatch Surge**: Real YouTube heatmaps show a **2.1× replay jump** in the final `85–100%` twist/loop segment on User 36 Shorts.

## v3 Studio Upgrades (Merged MIT `laSenu/roblox-in-this-town` + Cinema Directing)
- **3-Tier Render Routing:** Tier 1A **Blender 4.x (`bpy`)** script (`02_asset_library/blender/render_block_world_blender.py` + Poly Haven HDRI/Nishita Sun + CMU/Mixamo BVH), Tier 1B **Roblox Studio MCP** (`laSenu/roblox-in-this-town`), Tier 2 **Three.js/HTML `block-world`**.
- **Viral Camera & Hook Grammar:** `CAMERA_RIGS.frame0Hook()` (centered front-3/4 hero by 1.5s — 11/12 viral hits vs 0/5 flops), `playerCamera()` (`FOV 58–68°`, 2+ people in 25–60% of shots, 49–83% same-place continuity), `vertigoDollyZoom()` (`34°→62°` focal-compensated), and `whipPunchZoom()` (`easeOutExpo` + micro shake).
- **Zero-Clip Rigs & Comic Stickers:** Dedicated neck cylinder, open-front hair shell, `polygonOffset` face decals, `tpose` freeze animation, and `drawComicSticker2D()` (`???`, `!!!`, `AURA: 100%`).
- **Audio Precision:** `voice.py --tighten` (`vo_tighten` trims pauses `>140ms`), 10th profile `narrator_viral_lively` (210–255 WPM, F0 ~190 Hz), and hard `0 dB` `dead_silence` twist cutouts in `mix.py`.
- **11-Tab Excel Workbook:** Expanded to **100 videos (389.5M views)** + Tab `11_MIT_Frame_Benchmarks`, plus radial optical-flow zoom divergence in `analyze_videos.py`.

## v4 Measured Pass (December 12, 2026)

New folder `02_analysis/` holds the numbers we measure ourselves, not just the published ones.

| File | What it does |
|---|---|
| `02_analysis/Roblox_Shorts_Parameter_Master.xlsx` | 9 sheets: read-me, 96-video catalog, benchmark summary, our per-shot rows, before/after totals, style bible, gap analysis, asset list, backlog. Regenerate with `~/.venvs/ana/bin/python 02_analysis/build_master_workbook.py`. |
| `02_analysis/STYLE_BIBLE.md` | Exact values to copy: FOV, camera height, grade recipe, palette hex, shot length, loudness, silence drop. |
| `02_analysis/measure_ep1.json`, `measure_ep2.json` | Raw cuts, per-shot luma, motion, LUFS, true peak. |
| `tools/measure_video.py` | Measures any MP4: cuts, shot stats, loudness. |
| `tools/hsv_stats.py` | Mean HSV saturation and luma on the 0-1 scale the style targets use. |
| `tools/rerender_diner.sh` | Re-renders one section of an episode and upscales it back into the master. |

### What the measurement found in Ep. 1 and Ep. 2

| Parameter | Target | Ep. 1 v1 | Ep. 1 v2 | Ep. 2 v1 | Ep. 2 v2 |
|---|---|---|---|---|---|
| Mean HSV saturation | 0.45-0.75 | 0.313 | **0.491** | 0.252 | **0.451** |
| Mean luma | 0.27-0.55 | 0.524 | **0.463** | 0.606 | **0.530** |
| Bitrate | 6-9 Mbps | 4.69 | **6.48** | 3.83 | **5.29** |
| Median shot length | 1.4-2.6 s | 4.44 s | 4.44 s | 2.72 s | 2.72 s |

Fixes shipped in v2:

1. **Diner two-shot in Ep. 1 (23.4-36.4 s).** Stacked blocking: mayor high in frame, hero low behind the table, fov 58, camera pulled back to z 49.1. Both faces now read. No crop.
2. **Diner lighting.** Warm ceiling key + fill. Faces were in shadow.
3. **Front header wall.** Stops the sky sun leaking into the up-tilted ceiling shot.
4. **Grade pass.** `eq` saturation and contrast so the video stops looking pale; measured back into the 0.45-0.75 target.
5. **Bitrate.** crf 18, maxrate 11M, so YouTube keeps a cleaner stream.

Still open (see sheet `8 - Backlog`): Ep. 1 median shot is 4.44 s against a 1.4-2.6 s target, and Ep. 2 true peak is +0.1 dBTP against a -1.0 limit.
