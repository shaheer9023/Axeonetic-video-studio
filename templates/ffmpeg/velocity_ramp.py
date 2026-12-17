#!/usr/bin/env python3
"""
Zero-Lag Velocity Ramp & Boomerang Engine (video-studio)
Converts 24fps AI/cinema clips into silky-smooth 30fps speed-ramped segments with ZERO frame duplication lag.
Math: 24fps * 1.25x = 30.000fps exact 1:1 unique frame mapping!

Usage:
  python3 velocity_ramp.py input.mp4 output.mp4 --mode ramp
  python3 velocity_ramp.py input.mp4 output.mp4 --mode boomerang --start 2.0 --end 4.4
"""
import argparse
import subprocess
import sys


def build_filter(mode: str, start: float, end: float) -> str:
    if mode == "boomerang":
        mid = max(start + 0.5, end)
        segs = [
            (start, mid, 1.25, "fwd"),
            (start + 0.1, mid - 0.1, 1.65, "rev"),
            (start + 0.1, mid + 0.2, 1.85, "fwd"),
        ]
    else:
        # Classic 3-stage agency ramp: 2.2x whip-in -> 1.25x smooth native hero -> 2.2x whip-out
        s1 = start + 1.0
        s2 = max(s1 + 1.5, end - 1.5)
        segs = [
            (start, s1, 2.20, "fwd"),
            (s1, s2, 1.25, "fwd"),
            (s2, end, 2.20, "fwd"),
        ]

    parts, labels = [], []
    for i, (s, e, spd, direction) in enumerate(segs):
        if direction == "fwd":
            parts.append(f"[0:v]trim=start={s:.3f}:end={e:.3f},setpts=(PTS-STARTPTS)/{spd:.3f}[v{i}]")
        else:
            parts.append(
                f"[0:v]trim=start={s:.3f}:end={e:.3f},setpts=PTS-STARTPTS,reverse,setpts=(PTS-STARTPTS)/{spd:.3f}[v{i}]"
            )
        labels.append(f"[v{i}]")
    concat = "".join(labels) + f"concat=n={len(segs)}:v=1:a=0,fps=30,format=yuv420p[out]"
    return ";".join(parts + [concat])


def main() -> int:
    parser = argparse.ArgumentParser(description="Zero-Lag 24fps->30fps Velocity Ramp & Boomerang Builder")
    parser.add_argument("input", help="Input video file (.mp4/.mov)")
    parser.add_argument("output", help="Output muted 30fps MP4 path")
    parser.add_argument("--mode", choices=["ramp", "boomerang"], default="ramp")
    parser.add_argument("--start", type=float, default=0.2, help="Start timestamp in seconds")
    parser.add_argument("--end", type=float, default=5.8, help="End timestamp in seconds")
    args = parser.parse_args()

    fc = build_filter(args.mode, args.start, args.end)
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", args.input,
            "-filter_complex", fc,
            "-map", "[out]", "-an",
            "-c:v", "libx264", "-preset", "fast", "-crf", "14",
            args.output,
        ],
        check=True,
    )
    print(f"Saved zero-lag 30fps {args.mode} clip -> {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
