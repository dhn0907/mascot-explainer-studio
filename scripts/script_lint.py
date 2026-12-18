#!/usr/bin/env python3
"""
script_lint.py — Vietnamese Short-Form Spoken Script Linter (Khau 2 · v3.8)
Checks word count (145-175w ~ 45-53s), hook punchiness (<= 18w, no greetings),
TTS phrase length (ideal 7-12w, warn > 12w, fail > 22w), retention re-hook density, and Vietnamese AI cliches.
"""
import argparse
import json
import re
from pathlib import Path

AI_CLICHES_VI = [
    "trong thời đại", "trong bối cảnh", "không chỉ", "mà còn",
    "chìa khóa thành công", "hãy cùng tìm hiểu", "hãy cùng khám phá",
    "tóm lại là", "nhìn chung", "tối ưu hóa", "đột phá vượt bậc",
    "bứt phá ngoạn mục", "cơn sốt", "bí mật ít ai biết", "bạn có biết rằng",
    "trên hành trình", "mang lại giá trị", "đừng bỏ lỡ cơ hội",
]
HOOK_BANNED = ["xin chào", "chào các bạn", "hello", "hôm nay mình", "hôm nay tôi", "trong video này"]
CONTRAST_MARKERS = ["nhưng", "tuy nhiên", "ngược lại", "thực tế", "sai lầm", "sự thật", "vậy thì", "nhưng khoan", "tại sao", "?"]


def clean_spoken_text(raw: str) -> str:
    lines = []
    for line in raw.splitlines():
        s = line.strip()
        if not s or s.startswith(("#", "---", ">")):
            continue
        s = re.sub(r"\[[^\]]*\]", " ", s)
        s = re.sub(r"[*_`~]", "", s)
        s = re.sub(r"\s+", " ", s).strip()
        if s:
            lines.append(s)
    return "\n".join(lines)


def lint_script(text: str, target_min: int = 145, target_max: int = 175, wps: float = 3.3) -> dict:
    cleaned = clean_spoken_text(text)
    words = re.findall(r"\b\w+\b", cleaned, flags=re.UNICODE)
    total_words = len(words)
    est_sec = round(total_words / wps, 1) if total_words else 0.0
    sentences = [p.strip() for p in re.split(r"(?<=[.!?…])\s+|\n+", cleaned) if len(p.strip()) > 1]
    sent_lens = [len(re.findall(r"\b\w+\b", s, flags=re.UNICODE)) for s in sentences]
    mid_long_sents = [{"index": i + 1, "words": w, "text": sentences[i]} for i, w in enumerate(sent_lens) if 12 < w <= 22]
    long_sents = [{"index": i + 1, "words": w, "text": sentences[i]} for i, w in enumerate(sent_lens) if w > 22]

    hook_text = sentences[0] if sentences else ""
    hook_words = sent_lens[0] if sent_lens else 0
    hook_banned_hits = [b for b in HOOK_BANNED if b in hook_text.lower()]
    cliche_hits = [c for c in AI_CLICHES_VI if c in cleaned.lower()]
    rehooks = sum(1 for s in sentences[1:] if any(m in s.lower() for m in CONTRAST_MARKERS))
    expected_rehooks = max(2, total_words // 45)

    score = 100
    issues = []
    if total_words < target_min:
        score -= 12
        issues.append(f"Qua ngan ({total_words} tu < {target_min} tu, ~{est_sec}s).")
    elif total_words > target_max:
        score -= 12
        issues.append(f"Qua dai ({total_words} tu > {target_max} tu, ~{est_sec}s).")
    if hook_banned_hits:
        score -= 20
        issues.append(f"Mo dau rao don: {hook_banned_hits}")
    if hook_words > 18:
        score -= 10
        issues.append(f"Hook qua dai ({hook_words} tu > 18 tu).")
    if mid_long_sents:
        score -= min(10, len(mid_long_sents) * 2)
        issues.append(f"[WARN] Co {len(mid_long_sents)} cau 13-22 tu (v3.8 khuyen nghi 7-12 tu/nhip de VieNeu doc deu).")
    if long_sents:
        score -= min(20, len(long_sents) * 6)
        issues.append(f"Co {len(long_sents)} cau dai > 22 tu.")
    if cliche_hits:
        score -= min(25, len(cliche_hits) * 8)
        issues.append(f"Mui van AI: {cliche_hits}")
    if rehooks < expected_rehooks:
        score -= 10
        issues.append(f"It nhip giu chan ({rehooks} < {expected_rehooks}).")

    score = max(0, score)
    return {
        "lint_score": score,
        "verdict": "PASS" if score >= 85 and not hook_banned_hits else "NEEDS_FIX",
        "total_words": total_words,
        "estimated_duration_sec": est_sec,
        "avg_words_per_sentence": round(sum(sent_lens) / len(sent_lens), 1) if sent_lens else 0.0,
        "hook_words": hook_words,
        "ai_cliche_hits": cliche_hits,
        "rehook_beats": rehooks,
        "sentences_over_12w_warn": mid_long_sents,
        "long_sentences_over_22w": long_sents,
        "issues": issues,
    }


def main():
    parser = argparse.ArgumentParser(description="Lint Vietnamese short-form spoken video scripts")
    parser.add_argument("script_file", help="Path to .txt or .md script file")
    args = parser.parse_args()
    p = Path(args.script_file)
    res = lint_script(p.read_text(encoding="utf-8-sig"))
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
