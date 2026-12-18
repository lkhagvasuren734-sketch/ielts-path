"""Automatic speaking estimate from the transcript (used in the level-up exam so the result is immediate; AI or teacher feedback follows
and is shown separately). It measures only what a transcript can show: how much the student said against the task, sentence control,
vocabulary range, linking and pace when the duration is known. It is conservative and always labelled an estimate."""
import re

LINKERS = {"and", "but", "so", "because", "then", "also", "however", "although", "while", "when", "if", "for example", "for instance", "first",
           "after that", "finally", "therefore", "moreover", "on the other hand", "in addition", "as a result", "which", "who", "that"}
FILLERS = {"um", "uh", "er", "erm", "hmm", "like"}
MAX_RAW = 90.0


def score_speaking(transcript: str | None, min_words: int | None, duration_seconds: int | None = None) -> dict:
    text = (transcript or "").strip()
    words = re.findall(r"[A-Za-z']+", text)
    n = len(words)
    if n == 0:
        return {"score": 0.0, "words": 0, "flags": ["no_answer"], "estimate": True}
    lower = [w.lower() for w in words]
    target = max(5, min_words or 20)
    coverage = min(1.0, n / target)
    sentences = [s for s in re.split(r"[.!?]+|\n", text) if len(re.findall(r"[A-Za-z']+", s)) >= 3]
    sentence_pts = min(1.0, len(sentences) / max(2, target // 12))
    types = len(set(lower))
    variety = min(1.0, (types / n) / 0.55) if n >= 15 else 0.5 * min(1.0, types / 10)
    text_l = " ".join(lower)
    linkers = sum(1 for l in LINKERS if re.search(rf"\b{re.escape(l)}\b", text_l))
    link_pts = min(1.0, linkers / 3)
    fillers = sum(1 for w in lower if w in FILLERS)
    filler_pen = min(1.0, fillers / max(3, n / 8))
    pace = 1.0
    flags = []
    if duration_seconds and duration_seconds >= 5:
        wpm = n * 60 / duration_seconds
        pace = 1.0 if 70 <= wpm <= 190 else 0.6
        if wpm < 70:
            flags.append("slow_pace")
    if coverage < 0.6:
        flags.append("too_short")
    raw = 40 * coverage + 15 * sentence_pts + 20 * variety + 15 * link_pts + 10 * pace - 8 * filler_pen
    score = round(max(0.0, min(100.0, raw * 100 / MAX_RAW)), 1)
    return {"score": score, "words": n, "flags": flags, "estimate": True}
