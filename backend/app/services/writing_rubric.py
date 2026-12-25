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


# Words that describe the task rather than its topic: they don't count when checking relevance.
TASK_WORDS = {
    "write", "writing", "written", "words", "word", "least", "paragraph", "paragraphs", "sentence", "sentences", "essay", "letter",
    "email", "using", "use", "used", "describe", "description", "explain", "give", "reasons", "reason", "examples", "example",
    "relevant", "discuss", "views", "view", "opinion", "agree", "disagree", "extent", "short", "part", "task", "about", "your",
    "this", "that", "these", "those", "with", "from", "into", "what", "which", "when", "where", "why", "how", "who", "whom", "whose",
    "they", "them", "their", "there", "here", "have", "has", "had", "been", "being", "were", "will", "would", "should", "could",
    "some", "other", "others", "more", "most", "many", "much", "very", "also", "than", "then", "each", "every", "both", "either",
    "include", "including", "following", "statement", "respond", "responding", "consider", "evaluate", "argument", "arguments",
    "conclusion", "clear", "well", "supported", "reach", "different", "least", "four", "five", "three", "two", "six", "one",
    "first", "next", "last", "make", "made", "does", "doing", "formal", "informal", "structure", "structures", "grammar", "tense",
    "form", "forms", "unit", "answer", "question", "questions", "imagined", "real", "someone", "something", "plus", "carefully",
    "correctly", "least", "minimum", "summarise", "summarize", "report", "main", "features", "comparisons", "shown", "showing",
    # grammar terms used in task instructions
    "cleft", "participle", "clause", "clauses", "continuous", "simple", "present", "past", "future", "perfect", "verb", "verbs",
    "passive", "conditional", "conditionals", "subjunctive", "noun", "nouns", "plural", "preposition", "prepositions",
    "frequency", "expression", "expressions", "modal", "modals", "relative", "reporting", "adverb", "adverbs", "adjective",
    "adjectives", "advanced", "nuanced", "argumentative", "academic", "construction", "pattern", "patterns", "marker", "markers",
}
# Everyday words that appear in almost any answer, so they say nothing about the topic.
GENERIC_WORDS = {
    "people", "person", "time", "times", "thing", "things", "went", "going", "goes", "happen", "happened", "happens", "good",
    "better", "best", "like", "life", "think", "know", "want", "need", "really", "always", "never", "often", "usually", "today",
    "year", "years", "days", "week", "weeks", "last", "important", "just", "said", "says", "come", "came", "take", "took", "get",
    "gets", "great", "nice", "important", "long", "lot", "lots", "way", "ways", "feel", "felt", "help", "even", "still", "because",
}
_SUFFIXES = ("ations", "ation", "ings", "ing", "ies", "ied", "ers", "er", "est", "ed", "es", "ly", "s")


def _stem(w: str) -> str:
    w = w.lower().strip("'")
    for suf in _SUFFIXES:
        if len(w) - len(suf) >= 4 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def _keywords(prompt: str) -> set[str]:
    return {_stem(w) for w in re.findall(r"[A-Za-z][A-Za-z'-]+", prompt) if len(w) >= 4 and w.lower() not in TASK_WORDS and w.lower() not in GENERIC_WORDS}


def _ngrams(words: list[str], n: int) -> list[tuple]:
    return [tuple(words[i:i + n]) for i in range(len(words) - n + 1)]


def check_relevance(text: str, prompt: str | None, min_topic_words: int = 3) -> dict | None:
    """Share of the prompt's topic words that the answer uses. None when the prompt has too few topic words to judge."""
    kw = _keywords(prompt or "")
    if len(kw) < min_topic_words:
        return None
    used = {_stem(w) for w in re.findall(r"[A-Za-z][A-Za-z'-]+", text)}
    hits = sorted(k for k in kw if k in used or any(u.startswith(k) or k.startswith(u) for u in used if len(u) >= 5))
    needed = min(4, max(2, round(len(kw) * 0.2)))
    return {"score": min(1.0, len(hits) / needed), "hits": hits, "keywords": len(kw)}


def check_repetition(text: str, prompt: str | None) -> dict:
    """Repeated sentences, repeated phrases and text copied from the task. Returns the words that really count."""
    words = [w.lower() for w in re.findall(r"[A-Za-z']+", text)]
    n = len(words)
    seen, dup_words = set(), 0
    for s in _sentences(text):
        key = " ".join(re.findall(r"[a-z']+", s.lower()))
        if not key:
            continue
        if key in seen:
            dup_words += len(key.split())
        seen.add(key)
    grams = _ngrams(words, 4)
    counts: dict[tuple, int] = {}
    for g in grams:
        counts[g] = counts.get(g, 0) + 1
    repeated = sum(c - 1 for c in counts.values() if c > 1)
    phrase_ratio = repeated / len(grams) if grams else 0.0
    pwords = [w.lower() for w in re.findall(r"[A-Za-z']+", prompt or "")]
    pgrams = set(_ngrams(pwords, 5))
    copied_idx: set[int] = set()
    for i, g in enumerate(_ngrams(words, 5)):
        if g in pgrams:
            copied_idx.update(range(i, i + 5))
    copied = len(copied_idx)
    effective = max(0, n - dup_words - copied)
    return {"phrase_ratio": round(phrase_ratio, 3), "duplicate_sentence_words": dup_words, "copied_words": copied,
            "effective_words": effective}


def score_writing(text: str, min_words: int | None = None, required: str | None = None, prompt: str | None = None,
                  min_topic_words: int = 3) -> dict:
    """`min_topic_words`: a prompt with fewer topic words than this is not used to judge whether the answer is on topic."""
    words = re.findall(r"[A-Za-z']+", text)
    n = len(words)
    lower = [w.lower() for w in words]
    sentences = _sentences(text)
    target = max(min_words or 40, 8)
    text_l = " " + text.lower() + " "

    rep = check_repetition(text, prompt)
    rel = check_relevance(text, prompt, min_topic_words)
    # Task completion: proportion of the required length (capped), plus required item. Repeated sentences and text
    # copied from the task don't count towards the length.
    task = min(1.0, rep["effective_words"] / target)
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
    flags: list[str] = []
    # Off-topic answers: scale down by how little of the task's topic the answer covers.
    if rel is not None:
        criteria["relevance"] = rel["score"]
        if rel["score"] < 0.5:
            flags.append("off_topic")
        total *= 0.35 + 0.65 * rel["score"]
        if not rel["hits"]:
            total = min(total, 0.3)
    # Repetition: the same phrases again and again, repeated sentences, or the task copied out.
    rep_share = rep["phrase_ratio"] + (rep["duplicate_sentence_words"] / n if n else 0)
    if rep_share > 0.15:
        flags.append("repetitive")
        total *= max(0.4, 1 - rep_share)
    if n and rep["copied_words"] / n > 0.2:
        flags.append("copied_prompt")
    if n < 5:
        total = min(total, 0.1)
    return {
        # Capped at 90: an automatic rubric cannot confirm top-level accuracy; AI feedback can refine it.
        "score": round(total * 90, 1),
        "criteria": {k: round(v * 100) for k, v in criteria.items()},
        "word_count": n,
        "sentence_count": len(sentences),
        "linkers_used": [l for lvl in found.values() for l in lvl],
        "flags": flags,
        "effective_words": rep["effective_words"],
        "topic_words_used": rel["hits"] if rel else None,
        "method": "automatic_rubric",
    }
