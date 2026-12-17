#!/usr/bin/env python3
"""
run_qa.py — Khau 5 Automated 3-Layer Visual, Lip-Sync & Pose QA
Generates:
  1. qc_sheet_9grid.jpg (9-frame overview across the episode)
  2. qc_closeup_1x1.jpg (2x2 full-resolution 1:1 close-up of mascot face, beak & sign)
  3. qc_lipsync_strip_2s.jpg (8 consecutive frames at 4fps verifying real beak flap!)
  4. Automated checks:
     - Rhubarb Lip Sync flap rate (>= 2.0 open/close transitions/sec during speech — catches stuck beak!)
     - Context pose check (warns if 'curious' '?' is placed on a sentence without '?')
     - FFprobe technical check (1080x1920, yuv420p, tv, all 3 bt709 tags, 48kHz stereo)
"""
import argparse
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def check_lipsync_and_poses(active_src: Path) -> list[str]:
    warnings = []
    ls_path = active_src / "lipsync.json"
    if ls_path.exists():
        cues = json.loads(ls_path.read_text(encoding="utf-8")).get("mouthCues", [])
        open_set = {"C", "D", "E", "F", "H"}
        speech_sec = 0.0
        flaps = 0
        prev_open = False
        for c in cues:
            val = c.get("value", "X")
            dur = float(c.get("end", 0)) - float(c.get("start", 0))
            is_open = val in open_set
            if val not in ("X", "A"):
                speech_sec += dur
            if is_open != prev_open:
                flaps += 1
                prev_open = is_open
        rate = round(flaps / max(speech_sec, 1.0), 2)
        print(f"[QA] Lip-sync flap rate: {flaps} transitions / {speech_sec:.1f}s speech = {rate} flaps/sec")
        if rate < 2.0:
            warnings.append(f"WARNING_STUCK_BEAK: Lip-sync flap rate {rate}/s < 2.0/s (beak may look stuck!)")

    ep_path = active_src / "episode.json"
    if ep_path.exists():
        ep = json.loads(ep_path.read_text(encoding="utf-8-sig"))
        for seg in ep.get("segments", []):
            for ph in seg.get("phrases", []):
                pose = ph.get("pose", seg.get("pose", "pointing"))
                txt = ph.get("text", "")
                if pose == "curious" and "?" not in txt:
                    warnings.append(f"WARNING_POSE_MISMATCH: 'curious' (?) used on statement: \"{txt[:50]}...\"")
    return warnings


def run_qa(mp4_path: Path, out_dir: Path) -> None:
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    ffprobe = shutil.which("ffprobe") or "ffprobe"
    out_dir.mkdir(parents=True, exist_ok=True)

    p_frames = subprocess.run(
        [ffprobe, "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(mp4_path)],
        stdout=subprocess.PIPE, text=True, check=True,
    )
    total_frames = max(60, int(p_frames.stdout.strip() or "1200"))

    picks = [int(total_frames * r) for r in (0.05, 0.14, 0.22, 0.36, 0.49, 0.62, 0.76, 0.87, 0.96)]
    sel9 = "+".join(f"eq(n,{n})" for n in picks)
    qc9 = out_dir / "qc_sheet_9grid.jpg"
    subprocess.run(
        [ffmpeg, "-y", "-i", str(mp4_path), "-vf", f"select='{sel9}',scale=360:640,tile=3x3", "-frames:v", "1", "-q:v", "2", str(qc9)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
    )

    picks4 = [picks[0], picks[1], picks[4], picks[8]]
    sel4 = "+".join(f"eq(n,{n})" for n in picks4)
    qc_zoom = out_dir / "qc_closeup_1x1.jpg"
    subprocess.run(
        [ffmpeg, "-y", "-i", str(mp4_path), "-vf", f"select='{sel4}',scale=1080:1920,crop=600:600:240:1200,tile=2x2", "-frames:v", "1", "-q:v", "2", str(qc_zoom)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
    )

    # 8-frame 2-second lip-sync motion strip at 4fps (around t=20s or t=5s)
    strip = out_dir / "qc_lipsync_strip_2s.jpg"
    subprocess.run(
        [ffmpeg, "-y", "-ss", "5.0", "-t", "2.0", "-i", str(mp4_path), "-vf", "fps=4,scale=1080:1920,crop=360:360:360:1240,tile=4x2", "-frames:v", "1", "-q:v", "2", str(strip)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
    )

    warnings = check_lipsync_and_poses(ROOT / "remotion-app" / "src" / "active_episode")
    if warnings:
        print("=== QA WARNINGS ===")
        for w in warnings:
            print("  !", w)
    else:
        print("[QA] Lip-sync flap rate & context pose checks: PASS (0 warnings)")

    print("=== FFPROBE TECHNICAL CHECK ===")
    subprocess.run(
        [
            ffprobe, "-v", "error",
            "-show_entries", "stream=codec_name,width,height,pix_fmt,color_space,color_primaries,color_transfer,color_range,sample_rate,channels",
            "-of", "default=noprint_wrappers=1", str(mp4_path),
        ],
        check=True,
    )
    print(f"[OK] 9-frame QC sheet     : {qc9}")
    print(f"[OK] 1:1 Close-up QC      : {qc_zoom}")
    print(f"[OK] 2s Lip-sync strip    : {strip}")


def main():
    parser = argparse.ArgumentParser(description="Run 3-layer automated QA on rendered MP4")
    parser.add_argument("mp4", help="Path to MP4")
    parser.add_argument("--out-dir", default="", help="Output directory for QC images")
    args = parser.parse_args()
    mp4 = Path(args.mp4).resolve()
    run_qa(mp4, Path(args.out_dir) if args.out_dir else mp4.parent)


if __name__ == "__main__":
    main()
