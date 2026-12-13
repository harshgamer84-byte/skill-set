# Block World Style Bible v4 — exact values, measured

Every number here comes from one of two places:

1. **Published YouTube data** — 96 videos (36 that you sent, 30 top niche Shorts, 30 top niche longform): views, duration, width, height, fps, codec, bitrate, chapters, heatmaps.
2. **Our own frames** — Ep. 1 and Ep. 2 final MP4s measured with `ffmpeg` scene detection and `signalstats`.

Frame-level numbers for other channels' videos are **not** in this file. YouTube blocks media download from this machine, and copying their frames, voices or models is not something we do. See "Reference policy" at the end.

Live spreadsheet: `02_analysis/Roblox_Shorts_Parameter_Master.xlsx`.

---

## 1. Delivery numbers

| Parameter | Value | Note |
|---|---|---|
| Aspect | 9:16 | 1080x1920 master |
| Render scale | `res=0.6`, shadow 512–1024, aa=0 | then lanczos upscale |
| FPS | 18 now, 30 next | top cohort: 60 fps share 90% |
| Video encode | libx264, crf 18, maxrate 11M, yuv420p | 6–9 Mbps at 1080p |
| Audio | AAC 48 kHz stereo 192 kbps | -14.0 LUFS, peak ≤ -1.0 dBTP |
| File | `+faststart` | instant start on phone |

## 2. Colour (this is what looked cheap)

| Parameter | Target | Ep. 1 v1 | Ep. 1 v2 | Ep. 2 v1 | Ep. 2 v2 |
|---|---|---|---|---|---|
| Mean HSV saturation | 0.45 – 0.75 | 0.313 | **0.491** | 0.252 | **0.451** |
| Mean luma | 0.27 – 0.55 | 0.524 | **0.463** | 0.606 | **0.530** |
| Mean value | — | 0.632 | 0.618 | 0.696 | 0.686 |

Grade recipes that produced the v2 numbers:

```
Ep.1: eq=saturation=1.5:contrast=1.10:brightness=-0.045,unsharp=5:5:0.28
Ep.2: eq=saturation=1.9:contrast=1.14:brightness=-0.07,unsharp=5:5:0.28
```

Rule: measure first, then grade. Do not guess.

Palette in use:

| Use | Hex |
|---|---|
| day sky | `#CBEAFF` |
| golden hour | `#F39C6B` |
| neon pink | `#FF3FA4` |
| neon cyan | `#22D3EE` |
| brick | `#B45309` |
| skin base | `#F2C97D` |
| caption yellow | `#FFE03D` |
| caption ink | `#07090F` |

## 3. Camera

| Parameter | Value |
|---|---|
| Base FOV, 9:16 | 55–70° vertical |
| Street camera height | 2.0–3.2 m |
| Interior camera height | 1.3–1.7 m |
| Subject distance, two-shot | 3.5–4.5 m |
| Whip zoom | `46° → 27°`, easeOutExpo, shake 0.03 |
| Vertigo | `34° → 62°`, subject size locked |
| Two-shot in 9:16 | **stack, do not spread.** Tall character high, small character low. A 2.5 m horizontal span does not fit. |

**The diner lesson (Ep. 1, 23.4–36.4 s).** Old: camera at z 49.2, fov 64, both characters on one line. Result: the mayor sat on the frame edge and the hero was a hat sliver. Fix that worked:

```
hero  (-0.48, 0.06, 44.92)  facing +0.62 rad
mayor ( 0.34, 1.42, 45.42)  facing -0.62 rad, floating
aura  ( 0.36, 1.48, 45.48)  scale 0.66
soup  ( 0.02, 1.10, 45.62)
camera z 49.10 -> 48.70, y 1.34 -> 1.52, look at y 1.52 -> 1.62, fov 58
```

Two more fixes in the same set:

* Warm ceiling key `PointLight #FFD9A0, 1.15, distance 14` plus fill `#FFE7C4, 0.55`. Faces were in shadow before.
* Front header wall at `y 3.98, z 3.4` — stops the sun bloom leaking into the up-tilted ceiling shot.

## 4. Edit

| Parameter | Target | Ep. 1 | Ep. 2 |
|---|---|---|---|
| Median shot length | 1.4 – 2.6 s | 4.44 s (too slow) | 2.72 s (near) |
| Cuts, 45–60 s video | 24 – 34 | 15 | 26 |
| Two close-ups in a row | never | S07–S09 repeat the same framing | ok |
| Sticker density | 1 per 4–6 s | 1 per 3.3 s | ok |
| Cast in frame | 2+ people in 25–60% of shots | ok in street shots | ok |

## 5. Audio

| Parameter | Value |
|---|---|
| Loudness | -14.0 LUFS integrated |
| True peak | ≤ -1.0 dBTP (Ep. 2 measured +0.1 — needs a limiter) |
| Music duck | -8 to -12 dB under voice |
| Voice pace | 3.5–4.3 words per second |
| Silence drop | 0.8–2.2 s at 0 dB on the twist |
| Cast map | narrator_fast, hero_young, sidekick_comic, authority_elder, crowd_announcer |

## 6. World

* 6–10 props per set, one hero prop per episode (Ep. 1 cheddar signal, Ep. 2 permit printer).
* One lived-in place carries 50–80% of the cuts.
* Every set needs a back wall that is not empty: neon sign, window, shelf, or a light pool.

---

## 7. Reference policy (read this)

You asked for the voices and models of the channels you linked, copied and re-used. We do not do that.

* Their narration, character voices, music and 3D models are their own work and their own property. Ripping the audio and shipping it in our videos is copyright infringement, and YouTube's Content ID removes it.
* What we do instead: rebuild the same **idea** as our own asset. Blocky hero with a printed face, flat toy plastic, low camera, one town rule, one twist. Our assets are original and free to use everywhere — `02_asset_library/` has 20 `.glb` models, 6 Three.js modules, 10 SVG files, 10 voice profiles and 40+ SFX.
* What we do take from a reference video: the measurable pattern — shot count, shot length, cut rhythm, colour level, loudness, story beat order. Numbers are facts, not property.

To study a reference Short yourself, on your own signed-in machine:

```bash
pip install yt-dlp
yt-dlp -f "bv*+ba" -o "ref/%(id)s.%(ext)s" "<url>"
python3 tools/measure_video.py ref/<id>.mp4 ref/<id>.json
python3 tools/hsv_stats.py ref/<id>.mp4
```

That gives the same columns we hold for Ep. 1 and Ep. 2, so the ref and our video sit side by side in the spreadsheet.
