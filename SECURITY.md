# Security Policy

## Security & Privacy Guarantees
- **100% Local Execution:** All scripts (`velocity_ramp.py`, `master_audio_lufs.py`, Blender templates, and Remotion components) run strictly on your local machine using local `ffmpeg`, `blender`, and `node` binaries.
- **Zero Telemetry & Zero Secrets:** This repository contains no analytics, tracking beacons, hardcoded credentials, or API keys.
- **No Remote Pipe Execution:** `install.sh` never uses `curl | bash` or `sudo`. Optional upstream community skills (`rea-video`, `video-shotcraft`) are cloned transparently over HTTPS only when you explicitly pass `--with-upstream`.

## Reporting a Vulnerability
If you discover a security issue in any script or installer in this repository, please open a private security advisory on GitHub or contact the maintainer directly.
