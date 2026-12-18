#!/usr/bin/env python3
"""
build_audio.py — Generates VieNeu-TTS voiceover (48kHz, NO silenceremove),
timings.json, Vietnamese librosa RMS mouthCues (lipsync.json), and librosa beat grid (beats.json)
directly from an episode.json file.
"""
import argparse
import json
import shutil
import subprocess
from pathlib import Path

import librosa
import numpy as np
from vieneu import Vieneu

ROOT = Path(__file__).resolve().parent.parent

APPROVED_BGMS = {
    "bgm/bgm_pixabay_chill_piano.mp3",
    "bgm/bgm_o2_calm_mellow_81bpm_cc0.mp3",
    "bgm/bgm_o3_serious_piano_118bpm_cc0.mp3",
    "bgm/bgm_o4_upbeat_april_99bpm_cc0.mp3",
    "bgm/bgm_o5_modern_lofi_89bpm_cc0.mp3",
}


def validate_bgm(bgm_rel: str, root: Path = ROOT) -> Path:
    norm = str(bgm_rel).replace("\\", "/").lstrip("/")
    if norm not in APPROVED_BGMS:
        allowed = "\n  - ".join(sorted(APPROVED_BGMS))
        raise ValueError(
            f"[FAIL_UNAPPROVED_BGM] '{norm}' khong nam trong tu 5 bai nhac da duyet (Pixabay / Openverse CC0, khong can ghi nguon).\n"
            f"Chi duoc dung 1 trong 5 bai sau (xem remotion-app/public/bgm/README_MOODS.md):\n  - {allowed}"
        )
    log_path = root / "anti_repetition_log.json"
    if log_path.exists():
        try:
            recent = json.loads(log_path.read_text(encoding="utf-8-sig")).get("recent_episodes", [])
            if recent and str(recent[-1].get("bgm_file", "")).replace("\\", "/") == norm:
                print(f"[WARN_BGM_REPEAT] BGM '{norm}' trung voi tap ngay truoc ({recent[-1].get('id')}). Can nhac doi bai khac trong tu 5 bai.")
        except Exception:
            pass
    return root / "remotion-app" / "public" / norm


def find_ffmpeg() -> str:
    return shutil.which("ffmpeg") or "ffmpeg"


def get_duration(ffmpeg: str, path: Path) -> float:
    p = subprocess.run([ffmpeg, "-i", str(path)], stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    for line in p.stderr.splitlines():
        if "Duration:" in line:
            t = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = t.split(":")
            return int(h) * 3600 + int(m) * 60 + float(s)
    return 0.0


def make_silence(ffmpeg: str, path: Path, sec: float) -> None:
    subprocess.run(
        [ffmpeg, "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(sec), str(path)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
    )


def build_audio_pack(episode_json: Path, active_src_dir: Path, active_pub_dir: Path, work_dir: Path) -> dict:
    ffmpeg = find_ffmpeg()
    ep = json.loads(episode_json.read_text(encoding="utf-8-sig"))

    voice_name = ep.get("voice", "Hải Đăng")
    tempo = float(ep.get("voiceTempo", 0.99))
    audio_parts = work_dir / "audio_parts"
    audio_parts.mkdir(parents=True, exist_ok=True)
    active_src_dir.mkdir(parents=True, exist_ok=True)
    active_pub_dir.mkdir(parents=True, exist_ok=True)

    print(f"[TTS] Loading VieNeu-TTS (voice: {voice_name})...")
    tts = Vieneu()

    temp_files = []
    timeline = []
    cursor = 0.18

    lead = audio_parts / "_lead.wav"
    make_silence(ffmpeg, lead, 0.18)
    temp_files.append(lead)

    for seg in ep["segments"]:
        seg_start = cursor
        captions = []
        for idx, ph in enumerate(seg["phrases"]):
            raw_p = audio_parts / f"{seg['id']}_{idx}_raw.wav"
            wav_p = audio_parts / f"{seg['id']}_{idx}.wav"
            print(f"  TTS: {ph['text']}")
            audio = tts.infer(ph["text"], voice=voice_name)
            tts.save(audio, str(raw_p))

            raw_dur = get_duration(ffmpeg, raw_p)
            fade_out = max(0.05, raw_dur / tempo - 0.03)
            boost_db = seg.get("boost_db", 0.3)
            af = (
                f"atempo={tempo},equalizer=f=115:t=q:w=1.2:g=2.4,equalizer=f=3000:t=q:w=1.4:g=1.4,"
                f"volume={boost_db}dB,afade=t=in:st=0:d=0.015,afade=t=out:st={fade_out:.3f}:d=0.025"
            )
            subprocess.run(
                [ffmpeg, "-y", "-i", str(raw_p), "-af", af, "-ar", "48000", "-ac", "2", str(wav_p)],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
            )
            dur = get_duration(ffmpeg, wav_p)
            captions.append({
                "text": ph["text"],
                "hl": ph.get("hl", []),
                "pose": ph.get("pose", seg.get("pose", "pointing")),
                "start": round(cursor, 3),
                "end": round(cursor + dur, 3),
            })
            temp_files.append(wav_p)
            cursor += dur

            gap = float(ph.get("pauseAfter", 0.0))
            if gap > 0:
                gap_p = audio_parts / f"{seg['id']}_{idx}_gap.wav"
                make_silence(ffmpeg, gap_p, gap)
                temp_files.append(gap_p)
                cursor += gap

        pause_sec = float(seg.get("pause", 0.45))
        pause_p = audio_parts / f"{seg['id']}_pause.wav"
        make_silence(ffmpeg, pause_p, pause_sec)
        temp_files.append(pause_p)
        cursor += pause_sec

        timeline.append({
            "id": seg["id"],
            "pose": seg.get("pose", "pointing"),
            "start": round(seg_start, 3),
            "end": round(cursor, 3),
            "captions": captions,
        })

    concat_txt = audio_parts / "_concat.txt"
    concat_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in temp_files), encoding="utf-8")
    raw_wav = audio_parts / "_raw_full.wav"
    subprocess.run(
        [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), str(raw_wav)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
    )

    out_voice = active_pub_dir / "voice.mp3"
    subprocess.run(
        [ffmpeg, "-y", "-i", str(raw_wav), "-af", "loudnorm=I=-14.5:TP=-2.0:LRA=7", "-ar", "48000", "-b:a", "192k", str(out_voice)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
    )
    total_dur = get_duration(ffmpeg, out_voice)

    timings_obj = {"totalDuration": round(total_dur, 3), "segments": timeline}
    (active_src_dir / "timings.json").write_text(json.dumps(timings_obj, ensure_ascii=False, indent=2), encoding="utf-8")

    # Vietnamese-native RMS envelope lip-sync (replaces English-only Rhubarb — 0 frozen runs!)
    print("[LIPSYNC] Computing Vietnamese RMS syllable envelope (30fps, max hold 0.20s)...")
    v_proc = subprocess.run(
        [ffmpeg, "-v", "error", "-i", str(out_voice), "-ac", "1", "-ar", "22050", "-f", "f32le", "pipe:1"],
        stdout=subprocess.PIPE, check=True,
    )
    vy = np.frombuffer(v_proc.stdout, dtype=np.float32)
    rms = librosa.feature.rms(y=vy, frame_length=1024, hop_length=735, center=True)[0]
    n_frames = int(np.ceil(total_dur * 30))
    if len(rms) < n_frames:
        rms = np.pad(rms, (0, n_frames - len(rms)))
    else:
        rms = rms[:n_frames]

    cap_spans = [(c["start"], c["end"]) for s in timeline for c in s["captions"]]
    in_cap = np.array([any(a <= (i / 30.0) <= b for a, b in cap_spans) for i in range(n_frames)], dtype=bool)
    speech_vals = rms[in_cap & (rms > 0.004)]
    sil_thresh = float(max(0.012, np.percentile(speech_vals, 15))) if len(speech_vals) > 0 else 0.015
    kernel = np.ones(7, dtype=np.float32) / 7.0
    local_ma = np.convolve(rms, kernel, mode="same")

    states = []
    prev = False
    run_len = 0
    for i in range(n_frames):
        speaking_now = bool(in_cap[i] and rms[i] > sil_thresh)
        if not speaking_now:
            nxt = False
        else:
            raw_open = bool(rms[i] >= local_ma[i] * 0.94)
            if raw_open == prev:
                if run_len >= 6:  # hard anti-freeze cap: 6 frames = 0.20s
                    nxt = not prev
                else:
                    nxt = prev
            else:
                nxt = raw_open if run_len >= 3 else prev  # anti-jitter min 3 frames (~5-6 flaps/s)
        if nxt == prev:
            run_len += 1
        else:
            prev = nxt
            run_len = 1
        states.append(nxt)

    mouth_cues = []
    cur_start = 0
    for i in range(1, n_frames + 1):
        if i == n_frames or states[i] != states[cur_start]:
            mouth_cues.append({
                "start": round(cur_start / 30.0, 3),
                "end": round(i / 30.0, 3),
                "value": "D" if states[cur_start] else "X",
            })
            cur_start = i

    flaps = max(0, len(mouth_cues) - 1)
    speech_sec = float(in_cap.sum() / 30.0)
    lipsync_out = active_src_dir / "lipsync.json"
    lipsync_out.write_text(json.dumps({"mouthCues": mouth_cues}, indent=2), encoding="utf-8")
    print(f"[LIPSYNC] Done: {flaps} transitions / {speech_sec:.1f}s speech = {flaps/max(speech_sec,1):.2f} flaps/sec (max hold <= 0.20s)")

    # Run librosa beat detection on BGM (locked to 5 approved zero-credit tracks)
    bgm_rel = ep.get("bgmFile", "bgm/bgm_pixabay_chill_piano.mp3")
    bgm_path = validate_bgm(bgm_rel, ROOT)
    proc = subprocess.run(
        [ffmpeg, "-v", "error", "-i", str(bgm_path), "-t", str(int(total_dur) + 5), "-ac", "1", "-ar", "22050", "-f", "f32le", "pipe:1"],
        stdout=subprocess.PIPE, check=True,
    )
    y = np.frombuffer(proc.stdout, dtype=np.float32)
    tempo_bpm, beat_frames = librosa.beat.beat_track(y=y, sr=22050, units="frames")
    bpm = float(tempo_bpm[0]) if hasattr(tempo_bpm, "__len__") else float(tempo_bpm)
    if bpm < 60.0:
        print(f"[WARN_BGM_NO_BEAT] BGM '{bgm_rel}' BPM={bpm:.1f} < 60 (no clear rhythm! Pick a Pixabay/Openverse track with 75-120 BPM).")
    beat_times = librosa.frames_to_time(beat_frames, sr=22050)
    downbeats_frame = [int(round(t * 30)) for i, t in enumerate(beat_times) if i % 4 == 0]
    (active_src_dir / "beats.json").write_text(
        json.dumps({"bpm": round(bpm, 1), "downbeats_frame": downbeats_frame}, indent=2), encoding="utf-8"
    )

    print(f"[OK] Audio pack ready: {total_dur:.2f}s | BPM={bpm:.1f} | librosa RMS lipsync.json written")
    return timings_obj


def main():
    parser = argparse.ArgumentParser(description="Build TTS + Librosa RMS LipSync + Librosa Beats from episode.json")
    parser.add_argument("episode_json")
    args = parser.parse_args()
    ep_path = Path(args.episode_json).resolve()
    ep = json.loads(ep_path.read_text(encoding="utf-8-sig"))
    ep_id = ep["id"]
    build_audio_pack(
        ep_path,
        ROOT / "remotion-app" / "src" / "active_episode",
        ROOT / "remotion-app" / "public" / "active_episode",
        ROOT / "outputs" / ep_id / "_work",
    )


if __name__ == "__main__":
    main()
