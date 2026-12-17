#!/usr/bin/env python3
"""
Broadcast 2-Pass -14.0 LUFS Audio Master with 5-Frame Weaponized Dead Silence (video-studio)
Locks integrated loudness to -14.0 LUFS and True Peak <= -1.2 dBFS for Reels, TikTok, YouTube Shorts, & Paid Ads.

Usage:
  python3 master_audio_lufs.py input.wav output_master.wav --silence-at 12.83 --silence-dur 0.16
"""
import argparse
import json
import os
import re
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="2-Pass EBU R128 -14.0 LUFS Broadcast Audio Master")
    parser.add_argument("input", help="Input audio file (.wav/.mp3)")
    parser.add_argument("output", help="Output 48kHz stereo mastered WAV")
    parser.add_argument("--target-lufs", type=float, default=-14.0)
    parser.add_argument("--true-peak", type=float, default=-1.5)
    parser.add_argument("--silence-at", type=float, default=-1.0, help="Optional weaponized silence start (seconds)")
    parser.add_argument("--silence-dur", type=float, default=0.16, help="Silence duration in seconds (5 frames @ 30fps = 0.167s)")
    args = parser.parse_args()

    pre_wav = args.output + ".pre.wav"
    af_pre = "aformat=sample_rates=48000:channel_layouts=stereo"
    if args.silence_at >= 0:
        end_s = args.silence_at + args.silence_dur
        af_pre += f",volume='if(between(t,{args.silence_at:.3f},{end_s:.3f}),0,1)':eval=frame"
    af_pre += ",alimiter=limit=0.86:attack=3:release=40"

    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", args.input, "-af", af_pre, "-c:a", "pcm_s16le", pre_wav],
        check=True,
    )

    # Pass 1: Measure loudness
    p1 = subprocess.run(
        [
            "ffmpeg", "-y", "-i", pre_wav,
            "-af", f"loudnorm=I={args.target_lufs}:TP={args.true_peak}:LRA=6:print_format=json",
            "-f", "null", "-",
        ],
        capture_output=True, text=True, check=True,
    )
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S)
    if not m:
        raise RuntimeError("Failed to parse loudnorm pass-1 JSON")
    stats = json.loads(m.group(0))

    # Pass 2: Linear broadcast master
    ln = (
        f"loudnorm=I={args.target_lufs}:TP={args.true_peak}:LRA=6:linear=true:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", pre_wav, "-af", ln, "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", args.output],
        check=True,
    )
    os.remove(pre_wav)
    print(f"Mastered {args.output} -> Target {args.target_lufs} LUFS (TP <= {args.true_peak} dBFS)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
