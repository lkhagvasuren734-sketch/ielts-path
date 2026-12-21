"""Listening questions are asked in the order the answers are heard in the recording."""
import re

STOP = set("what which where when does did are the this that they their with from have has will would about there been were your them then than into some more most very much many".split())


def _toks(s: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9']+", s.lower()) if (len(w) >= 4 or w.isdigit()) and w not in STOP}


def _answer_text(q: dict) -> str:
    ca = q.get("correct_answer") or {}
    if "key" in ca:
        return next((str(o.get("text", "")) for o in q.get("options") or [] if o.get("key") == ca["key"]), "")
    if "accepted" in ca and ca["accepted"]:
        return str(ca["accepted"][0])
    return ""


def _position(q: dict, sentences: list[set[str]]) -> int | None:
    """Index of the sentence that holds the evidence for q, or None when it is not clear."""
    prompt, answer = _toks(q["prompt"]), _toks(_answer_text(q))
    scores = [len(prompt & s) + 2 * len(answer & s) for s in sentences]
    if not scores:
        return None
    best = max(scores)
    if best < 4 or scores.count(best) > 1:
        return None
    return scores.index(best)


def recording_order(script: str, questions: list[dict]) -> list[int]:
    """Question indexes in recording order. A question whose evidence is unclear stays right after the one before it."""
    sentences = [_toks(s) for s in re.split(r"(?<=[.?!])\s+", script) if s.strip()]
    keys, last = [], 0
    for q in questions:
        p = _position(q, sentences)
        last = last if p is None else p
        keys.append(last)
    return sorted(range(len(questions)), key=lambda i: (keys[i], i))
