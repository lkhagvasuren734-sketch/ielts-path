"""Automatic writing rubric used when AI feedback is not configured (and as a sanity check when it is).

It measures observable features only: task completion (length), sentence control, vocabulary range,
cohesion (linking devices), and mechanics. It is deliberately conservative and is always labelled as an
automatic estimate. AI feedback (Phase 4) replaces it with criterion-level feedback when enabled.
"""
import re

LINKERS = {
    "basic": {"and", "but", "so", "because", "then", "also", "or"},
    "intermediate": {"however", "although", "while", "whereas", "therefore", "moreover", "furthermore", "for example",
                     "for instance", "in addition", "on the other hand", "as a result", "firstly", "secondly",
                     "finally", "in conclusion", "unless", "since", "despite", "even though"},
    "advanced": {"nevertheless", "consequently", "notwithstanding", "conversely", "admittedly", "thus", "hence",
                 "in contrast", "to some extent", "it could be argued", "not only"},
}
SUBORDINATORS = {"because", "although", "while", "whereas", "if", "when", "which", "who", "that", "since", "unless", "whose", "where"}


def _sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if p.strip()]


def score_writing(text: str, min_words: int | None = None, required: str | None = None) -> dict:
    words = re.findall(r"[A-Za-z']+", text)
    n = len(words)
    lower = [w.lower() for w in words]
    sentences = _sentences(text)
    target = max(min_words or 40, 8)
    text_l = " " + text.lower() + " "

    # Task completion: proportion of the required length (capped), plus required item.
    task = min(1.0, n / target)
    if required and required.lower() not in text_l:
        task *= 0.6

    # Vocabulary range: lexical diversity on the first 100 words + long-word ratio.
    sample = lower[:100]
    ttr = len(set(sample)) / len(sample) if sample else 0
    long_ratio = sum(1 for w in sample if len(w) >= 7) / len(sample) if sample else 0
    vocab = min(1.0, max(0.0, (ttr - 0.35) / 0.4) * 0.7 + min(1.0, long_ratio / 0.2) * 0.3)

    # Sentence control: capitalised starts, end punctuation, sensible length, some complexity.
    if sentences:
        caps = sum(1 for s in sentences if s[0].isupper()) / len(sentences)
        ends = sum(1 for s in sentences if s.rstrip()[-1:] in ".!?") / len(sentences)
        avg_len = n / len(sentences)
        length_ok = 1.0 if 8 <= avg_len <= 28 else 0.6 if 5 <= avg_len <= 40 else 0.3
        complex_ratio = sum(1 for s in sentences if any(f" {w} " in f" {s.lower()} " for w in SUBORDINATORS)) / len(sentences)
        grammar = caps * 0.25 + ends * 0.25 + length_ok * 0.25 + min(1.0, complex_ratio / 0.5) * 0.25
    else:
        grammar = 0.0
    # Very common learner errors that are cheap to detect.
    errors = len(re.findall(r"\b(i)\b", text)) + len(re.findall(r"\b(he|she|it) (don't|have)\b", text.lower())) \
        + len(re.findall(r"\b(a) [aeiou]", text.lower())) + len(re.findall(r"\bdidn't \w+ed\b", text.lower()))
    grammar = max(0.0, grammar - 0.05 * errors)

    # Cohesion: range of linking devices.
    found = {lvl: sorted(l for l in LINKERS[lvl] if f" {l} " in text_l or f" {l}," in text_l) for lvl in LINKERS}
    cohesion = min(1.0, len(found["basic"]) * 0.12 + len(found["intermediate"]) * 0.25 + len(found["advanced"]) * 0.35)

    weights = {"task": 0.25, "grammar": 0.3, "vocabulary": 0.25, "cohesion": 0.2}
    criteria = {"task": task, "grammar": grammar, "vocabulary": vocab, "cohesion": cohesion}
    total = sum(criteria[k] * w for k, w in weights.items())
    if n < 5:
        total = min(total, 0.1)
    return {
        # Capped at 90: an automatic rubric cannot confirm top-level accuracy; AI feedback can refine it.
        "score": round(total * 90, 1),
        "criteria": {k: round(v * 100) for k, v in criteria.items()},
        "word_count": n,
        "sentence_count": len(sentences),
        "linkers_used": [l for lvl in found.values() for l in lvl],
        "method": "automatic_rubric",
    }
