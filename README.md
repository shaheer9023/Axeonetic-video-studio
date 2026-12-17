<div align="center">

# 🎬 Video Studio Skill (`video-studio`)

### **One Unified AI Video Editing, Motion Graphics, 3D & VFX Skill for Coding Agents**

**Stop juggling 30+ scattered Remotion, Blender, FFmpeg, and VFX skills.**  
Call **`video-studio`** in any chat — get agency-grade FOOH commercials, SaaS product promos, zero-lag speed-ramps, Blender raytraced 3D packshots, and broadcast `-14.0 LUFS` audio in one clean workflow.

[![License: MIT](https://img.shields.io/badge/License-MIT-crimson.svg?style=for-the-badge)](LICENSE)
[![Agents](https://img.shields.io/badge/Works%20With-Antigravity%20%7C%20Claude%20Code%20%7C%20Cursor%20%7C%20Codex-111116?style=for-the-badge)](#quick-install)
[![Stack](https://img.shields.io/badge/Engine-Remotion%20%2B%20Blender%20%2B%20FFmpeg-FFD15C?style=for-the-badge&logoColor=black)](#whats-inside)
[![Security](https://img.shields.io/badge/Telemetry-Zero%20%7C%20100%25%20Local-16a34a?style=for-the-badge)](SECURITY.md)

</div>

---

## Why `video-studio`?

Most AI video-editing repos dump 40–700 separate skill files into your agent's context window — overflowing token budgets and forcing you to guess which skill to invoke for Remotion vs. Blender vs. FFmpeg vs. audio mastering.

**`video-studio` fixes that permanently:**
- **1 Master Entrypoint (`SKILL.md`):** Auto-routes every video task to the exact template or module needed on demand.
- **Zero-Lag `24fps → 30fps` Engine:** Eliminates the choppy `7fps` stuttering caused by naive slow-mo `setpts` on `24fps` AI clips (`24fps × 1.25× = 30.000fps` exact 1:1 unique frame mapping).
- **Zero-Black-Gap Transitions:** Pre-built Remotion components with `+12f` overlapping Whip-Pans, Z-Axis Crash Zoom-In/Pull-Out, Rotational Whip-Spins, Electric Lightning, and RGB Chromatic Split punches.
- **Blender 5.x Raytraced 3D Templates:** Headless transparent RGBA 3D hero packshots & 3D lens-wipe transitions.
- **Broadcast `-14.0 LUFS` Audio Mastering:** 2-pass EBU R128 loudness normalization (`True Peak ≤ -1.0 dBFS`) with **5-frame Weaponized Dead Silence** gating before your beat drop.
- **5-Gate Approval Workflow:** Inspect keyframes, clips, and audio *before* final render so you never waste generation credits.

---

## Architecture

```mermaid
flowchart LR
    U["User Prompt: 'use video-studio ...'"] --> R["SKILL.md Master Router"]
    R --> A["Reference Reverse-Engineering\n(Optional: rea-video)"]
    R --> B["Zero-Lag FFmpeg Velocity\n(velocity_ramp.py • 1.25x = 30fps)"]
    R --> C["Blender 5.x Raytraced 3D\n(hero_packshot_3d.py • RGBA)"]
    R --> D["Remotion Motion Engine\n(SeamlessTransitions.tsx • 0 Black Gaps)"]
    R --> E["Broadcast Audio Master\n(master_audio_lufs.py • -14.0 LUFS)"]
    A & B & C & D & E --> QA["Gate QA: ffprobe • blackdetect • ebur128 • 24f Storyboard"]
    QA --> OUT["Final Broadcast MP4 (1080x1920 / 16:9 • bt709)"]
```

---

## Quick Install

**100% transparent local install** — zero `curl | bash`, zero `sudo`, zero telemetry.

```bash
git clone https://github.com/shaheer9023/Axeonetic-video-studio.git
cd Axeonetic-video-studio

# Install core skill + Remotion, FFmpeg & Blender templates (auto-detects Antigravity / Claude Code / Cursor / Codex)
./install.sh

# Optional: Also pull open-source Apache-2.0 upstream modules (rea-video + video-shotcraft)
./install.sh --with-upstream
```

Target a specific coding agent if preferred:
```bash
./install.sh --target claude        # ~/.claude/skills/video-studio
./install.sh --target antigravity   # ~/.gemini/config/skills/video-studio
./install.sh --target cursor        # ~/.cursor/skills/video-studio
./install.sh --target codex         # ~/.codex/skills/video-studio
./install.sh --target all           # All of the above
```

---

## How to Use in Any Chat

Once installed, never guess skill names again. Just start your prompt with **`use video-studio`**:

- *"Use `video-studio` to produce a 30s vertical FOOH brand commercial with 5-gate approvals."*
- *"Use `video-studio` to speed-ramp my 24fps clips to butter-smooth 30fps with reverse boomerangs."*
- *"Use `video-studio` to build a Remotion edit with zero black-gap whip-pans, crash zooms, and a Blender 3D end-card."*
- *"Use `video-studio` to master my soundtrack to -14.0 LUFS with 5 frames of dead silence before the 13.0s drop."*
- *"Use `video-studio` to reverse-engineer this reference Reel shot-by-shot into a VIDEO.md blueprint."*

---

## What's Inside

```text
video-studio-skill/
├── SKILL.md                                    # Unified master router + 5-Gate & craft standards
├── install.sh                                  # Safe multi-agent installer (Antigravity/Claude/Cursor/Codex)
├── templates/
│   ├── remotion/
│   │   └── SeamlessTransitions.tsx             # +12f zero-black-gap whip/crash-zoom/spin + RGBSplit + 35mm Grain
│   ├── ffmpeg/
│   │   ├── velocity_ramp.py                    # Zero-lag 24fps->30fps (1.25x) speed-ramp & reverse boomerang CLI
│   │   └── master_audio_lufs.py                # 2-pass EBU R128 -14.0 LUFS master + 5-frame weaponized silence
│   └── blender/
│       └── hero_packshot_3d.py                 # Headless Blender 5.x raytraced 3D RGBA product turntable
├── SECURITY.md                                 # 100% local, zero telemetry, zero secrets guarantee
└── LICENSE                                     # MIT License
```

---

## Prerequisites (Local Free Tools)

- **FFmpeg** (`brew install ffmpeg` on macOS) — speed-ramps, audio mastering, `blackdetect`, storyboards
- **Node.js 20+** & **Remotion 4.x** — programmatic motion graphics & compositing
- **Blender 5.x** *(optional)* — raytraced 3D packshots & lens wipes
- **uv** *(optional)* — isolated CLI install when using `--with-upstream` for `rea-video`

---

## Security & Legal

- **License:** [MIT](LICENSE) — 100% free for personal, agency, and commercial use.
- **Privacy & Security:** Zero telemetry, zero hardcoded keys, zero external network calls during editing. Read [SECURITY.md](SECURITY.md).
- **Upstream Credits:** When `--with-upstream` is enabled, `install.sh` cleanly fetches these amazing Apache-2.0 open-source community projects from their official GitHub repositories:
  - [`JuneYaooo/rea-video`](https://github.com/JuneYaooo/rea-video) — shot-level video reverse-engineering & `VIDEO.md` blueprints
  - [`Vincentwei1021/video-shotcraft`](https://github.com/Vincentwei1021/video-shotcraft) — 124+ Remotion cinematic shot recipes & product promo workflows

---

<div align="center">

Built by **Shaheer Ahmad** ([Axeonetic](https://axeonetic.tech) • [LinkedIn](https://www.linkedin.com/in/shaheer9023))  
If this saves you hours of video editing & skill-juggling, drop a ⭐ on the repo!

</div>
