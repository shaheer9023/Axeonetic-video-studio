---
name: video-studio
description: >-
  Unified all-in-one AI Video Editing, Production, VFX, 3D, and Motion Graphics Studio skill for coding agents (Antigravity, Claude Code, Cursor, Codex). Use this SINGLE skill for any video workflow: viral FOOH & brand commercials, SaaS/product launch promos, Remotion motion graphics & seamless zero-black-gap transitions, Blender raytraced 3D packshots & lens wipes, zero-lag FFmpeg speed-ramps & -14 LUFS broadcast audio mastering, and shot-by-shot reference reverse-engineering.
---

# Unified Video Studio (`video-studio`)

**One master skill for every video production & editing workflow.** Instead of juggling 30+ scattered Remotion, Blender, FFmpeg, and VFX skills, start here and load only the targeted template or optional upstream module needed for the current request.

---

## 1. Automatic Task-to-Module Router

| Task | Built-in Template / Optional Module |
|---|---|
| **Reverse-engineer a reference video / Reel** | Run `rea-video` CLI (if installed) + read `modules/rea-video/SKILL.md` for shot-level optical flow, stems, and `VIDEO.md` blueprints. |
| **SaaS / Product Promo & 124+ Motion Shot Recipes** | Read `modules/video-shotcraft/SKILL.md` + `templates/remotion/SeamlessTransitions.tsx`. |
| **Viral FOOH / Brand Commercial** (AI Video + Blender 3D + Remotion) | Follow the **5-Gate Production Workflow** below + `templates/ffmpeg/velocity_ramp.py` + `templates/remotion/SeamlessTransitions.tsx`. |
| **Zero-Lag Speed-Ramps & Reverse Boomerangs** | Use `templates/ffmpeg/velocity_ramp.py` (enforces `24fps × 1.25× = 30fps` 1:1 native frame mapping). |
| **Broadcast `-14.0 LUFS` Audio Mastering & 5-Frame Silence** | Use `templates/ffmpeg/master_audio_lufs.py` (exact 2-pass `loudnorm`, `True Peak ≤ -1.0 dBFS`). |
| **Blender 3D Raytraced Packshots & 3D Lens-Wipe Transitions** | Use `templates/blender/hero_packshot_3d.py` and `templates/blender/cursor_lens_wipe_3d.py` (transparent RGBA sequences). |

---

## 2. The 5-Gate Production Workflow (Zero Wasted Credits)

For any multi-stage commercial or high-craft video, pause cleanly for user approval at each gate:
1. **Gate 1 — Research & Blueprint:** Brand assets / reference breakdown + exact frame-level shot plan.
2. **Gate 2 — Keyframes QA:** High-res keyframes contact sheet visually inspected before generating video.
3. **Gate 3 — Video Clips 1-by-1:** Generate clips sequentially, verify `ffprobe` + unique SHA-256 hashes + QA strips.
4. **Gate 4 — Audio Master Audition:** Deliver a mastered `-14.0 LUFS` preview MP3 and get sign-off BEFORE final video render.
5. **Gate 5 — Final Composite & Full QA:** Render `H.264 High`, `yuv420p`, `bt709` MP4 + inspect a 16–24 frame storyboard + transition midpoint audit + `ffmpeg blackdetect` (`0` black frames) + `ebur128` LUFS.

---

## 3. Non-Negotiable Craft & Smoothness Standards

### A. Zero-Lag Frame Cadence (`24fps × 1.25× = 30.000fps`)
- Most AI video generators output **`24.00fps`**. Never slow a `24fps` clip down to `0.28×–0.45×` with plain FFmpeg `setpts` (that drops to `7–10fps` duplicated frames and looks like stuttering/lag), and never insert artificial `tpad` freeze-frame stalls.
- On a `30fps` Remotion timeline, run hero segments at **`≥ 1.25×`** (`24 × 1.25 = 30` exact unique frames/sec) and whip-in/whip-out ramps at **`2.0×–2.6×`**.
- Apply `<CameraMotionBlur shutterAngle={150} samples={6}>` **strictly on transition overlap windows** — never over mid-shot hero impacts or camera shakes where it blurs the main subject.

### B. Zero Black-Gap Transitions & Visual Variety
- Never place two `<Sequence>` blocks back-to-back with a slide-in over a black background. Extend every outgoing shot by **`+12 frames`** overlapping the incoming shot so both move in lockstep.
- Mix transition styles across cuts so edits never feel repetitive:
  - Seamless Overlapping Whip-Pans (`0 → ±1080` out / `∓1080 → 0` in)
  - Z-Axis Crash Zoom-In (`1.0 → 2.8×`) → Pull-Out (`2.2× → 1.0×`)
  - Rotational Whip-Spins (`0° → -48°` / `+48° → 0°`)
  - Typography Letterform Match-Zoom Tunnels (zooming through a letterform like `O`)
  - Raytraced Blender 3D Lens Fly-Through Wipes (`24f` RGBA)
  - Procedural Electric Lightning & 4-Frame RGB Chromatic Split impact punches.

### C. Broadcast-Grade Unified Audio (`-14.0 LUFS`)
- Use **one cohesive music track** end-to-end — never stitch two unrelated songs/tempos together.
- Mute 100% of raw AI clip audio in Remotion (`muted`) and drive the mix from one lossless `48kHz Stereo` WAV.
- Gate **5 frames (`150–167ms`) of Weaponized Dead Silence** immediately before the main beat drop, layer Rule-of-Three Cinema SFX (sub-boom + whip/whoosh + high-passed foley), and run **2-pass `loudnorm`** to lock **`-14.0 LUFS`** and **`True Peak ≤ -1.0 dBFS`**.
