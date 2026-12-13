---
name: block-world-assets
description: Reusable modular 3D (Three.js + 20 standalone GLBs + Blender 4.x script), 2D (Canvas + 10 SVGs), and Audio (10 Kokoro voice profiles, 40+ SFX, 6 BGM beds) asset library for Roblox / "In This Town" style animations, YouTube Shorts (9:16), longform (16:9) and interactive HTML. Includes measured camera, colour-grade and framing rules that stop a render looking cheap.
---
# Block World Assets v4

Local copy: `/workspace/chats/d5b0def6bd4449dce4bd01a2/skill-set/` (folder `02_asset_library/`). Clone fallback: `https://github.com/harshgamer84-byte/skill-set`.

All assets are original procedural models, shaders, vector art and synthesised audio. Free to reuse. We never copy another channel's voice, audio or models.

## 1. Three rendering tiers
- Tier 1A Blender 4.x cinema: `blender/render_block_world_blender.py`, Cycles/EEVEE Next, 60 FPS 2K/4K, vertigo camera.
- Tier 1B Roblox Studio MCP: native Studio maps (MIT project `laSenu/roblox-in-this-town`).
- Tier 2 Three.js / HTML: zero-install code pipeline in `3d/` and `2d/`.

## 2. 3D modules (`3d/`)
- `materials.js`: 16 PBR materials - studPlastic, smoothPlastic, woodPlank, brick, stone, cobble, asphalt, grass, roofShingle, windowGlass, neon, metal, ice, lava, water, marble, outline.
- `skies_and_lighting.js`: GLSL SkyDome + clouds + stars, 10 moods - sunnyTown, goldenSunset, stormRain, foggyMystery, worldOnFire, nightNeon, bloodMoon, snowyAlpine, marsSciFi, voidArena.
- `characters.js`: riggable R6/R15 `BlockCharacter`, 10 presets, 16 canvas faces, 14-15 animations (`tpose`, `sit`), `equipRight()` / `equipLeft()`.
- `environments.js`: `buildHouse` (5 styles), `buildClockTower` (`userData.setTime(h,m)`), `buildStreetSegment`, `buildTree` (5 types), `buildGroundAndMountains`, `buildClassicTown`, `buildChessArena`, `buildStoneWell`.
- `weapons_and_props.js`: 16 models - spiritSword, katana, lightningSpear, warHammer, knightShield, magicStaff, laserRifle, stoneGuardianStatue, sheriffStar, gavel, fateCoin, pillBottle, potatoProp, chessKing, f1Car, auraCrystal.
- `vfx_and_camera.js`: 7 VFX + 10 camera rigs - frame0Hook, playerCamera (FOV 58-68), vertigoDollyZoom, whipPunchZoom, dollyIn, orbitHero, giantReveal, combatShake, townFlyover, fovPunch.
- `export_glb.mjs`: standalone binary GLB exporter.

## 3. Standalone models (`glb_models/`, 20 files)
Characters (8): char_hero, char_civilian, char_villain_boss, char_sheriff, char_knight, char_dragon_kin, char_insect_mantis, char_giant_titan.
World (9): classic_town_full, clock_tower, house_suburban, house_medieval, street_segment, trees_pack, ground_and_mountains, chess_arena, stone_well.
Props (3): weapons_pack, stone_guardian_statue, story_props_pack.

## 4. 2D (`2d/`)
`block_world_2d.js`: `drawTownBackground2D`, `drawBlockCharacter2D`, `drawSpeedLines2D`, `drawViralCaption2D` (safe zone y=70%), `drawComicSticker2D`. `svg_pack/`: 10 standalone SVG files.

## 5. Audio (`audio/`)
- `voice_profiles.json`: 10 Kokoro-82M blend + DSP profiles (narrator_viral_lively 210-255 WPM, narrator_fast, narrator_epic, hero_young, female_lead, villain_boss, sidekick_comic, authority_elder, inner_whisper, crowd_announcer).
- `synth_sfx_bgm.py`: numpy/scipy 48 kHz synth, 40+ SFX, 6 BGM beds. 12 WAV previews in `samples/`.
- `mix.py`: hard 0 dB dead-silence cutouts, -14 LUFS mastering.

## 6. Exact values (measured, v4)
Copy these. Do not re-invent them. Full table: `02_analysis/STYLE_BIBLE.md`.

| Parameter | Value |
|---|---|
| Delivery | 9:16, 1080x1920, render `res=0.6` then lanczos, crf 18, maxrate 11M, +faststart |
| FPS | 18 minimum, 30 preferred (top cohort: 90% at 60) |
| Mean HSV saturation | 0.45 - 0.75 per video |
| Mean luma | 0.27 - 0.55 per video |
| Grade | `eq=saturation=1.5:contrast=1.10:brightness=-0.045,unsharp=5:5:0.28` |
| Palette | sky `#CBEAFF`, sunset `#F39C6B`, neon pink `#FF3FA4`, neon cyan `#22D3EE`, brick `#B45309`, caption yellow `#FFE03D` |
| Base FOV | 55-70 vertical; street camera 2.0-3.2 m, interior 1.3-1.7 m |
| Median shot length | 1.4 - 2.6 s; 24-34 cuts for a 45-60 s Short |
| Loudness | -14.0 LUFS, true peak <= -1.0 dBTP, music ducked -8 to -12 dB |
| Voice pace | 3.5-4.3 words per second |

## 7. Framing rules that fix a cheap shot
1. **Two-shot in 9:16: stack, do not spread.** A 2.5 m horizontal span does not fit. Put the tall character high in frame, the small one low, and keep 3.5-4.5 m to the camera.
2. **Never crop a face at the frame edge.** Move the look-at point, not the actor. Test with one still per cut before the full render.
3. **Interior needs its own key light.** One warm `PointLight` at ceiling height plus a small fill. Neon alone leaves faces flat and grey.
4. **Close the set.** A missing front wall lets the sky sun bloom into up-tilted shots. Add a header wall or a thicker roof.
5. **No two close-ups in a row.** Change angle by 30 degrees or size by 1.6x.
6. **Measure after you grade.** `tools/hsv_stats.py` and `tools/measure_video.py` give saturation, luma, cut list and loudness in one pass.

## 8. Benchmarks
96 viral videos, 370M views: Shorts median 170 s, 60 FPS in 90% of top Shorts, 41% upload 4K `2160x3840` for the high-bitrate codec tier, longform resets stakes every 108 s, replay surge in the last 15%.

## How to use
1. Pick the tier: Three.js for speed, Blender or Roblox Studio for final quality.
2. Copy the module you need and keep the material and lighting presets.
3. Reuse the GLB files for fixed props instead of rebuilding them in code.
4. Check `manifest.json` for the asset index, `02_analysis/STYLE_BIBLE.md` for the numbers.
