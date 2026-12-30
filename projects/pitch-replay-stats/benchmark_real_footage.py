"""Real footage benchmark harness for Pitch Replay.

Usage:
  python benchmark_real_footage.py CLIP.mp4 LANDMARKS.json

LANDMARKS.json is a list of {"image": [x, y], "pitch": [x_m, y_m]}
with image points normalized 0 to 1 at the calibration frame.
Prints detection, tracking, and ball coverage metrics only.
No footage is copied or published by this script. A benchmark
run does not prove Veo parity: identity accuracy and event
accuracy still need human checking against the replay.
"""
import json
import statistics
import sys
from pathlib import Path

from app import analyse_video


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    clip = Path(sys.argv[1])
    landmarks = json.loads(Path(sys.argv[2]).read_text())
    result = analyse_video(clip, landmarks, calibration_time=2)
    frames = result["frames"]
    counts = [len(f["players"]) for f in frames]
    interp = sum(1 for f in frames for p in f["players"] if p.get("interpolated"))
    audit = result["player_track_audit"]
    ball = result["ball_track_audit"]
    diag = result["diagnostics"]
    report = {
        "clip": clip.name,
        "version": result["version"],
        "sampled_frames": len(frames),
        "players_per_frame_mean": round(statistics.mean(counts), 1) if counts else 0,
        "players_per_frame_median": statistics.median(counts) if counts else 0,
        "players_per_frame_min": min(counts) if counts else 0,
        "players_per_frame_max": max(counts) if counts else 0,
        "distinct_tracks": audit["distinct_tracks"],
        "track_segments": audit["total_segments"],
        "within_span_coverage_pct": audit["within_span_coverage_pct"],
        "interpolated_entries": interp,
        "ball_coverage_pct": ball["ball_coverage_pct"],
        "ball_found_frames": result["analysis"]["ball_found_frames"],
        "camera_compensated_frames": result["analysis"]["camera_compensated_frames"],
        "quality_score": diag["quality_score"],
        "quality_grade": diag["quality_grade"],
        "track_fragmentation": diag["track_fragmentation"],
        "max_jump_m": diag.get("max_jump_m"),
        "mean_jump_m": diag.get("mean_jump_m"),
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
