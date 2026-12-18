"""Specific feedback for a wrong objective answer, built from the unit the question belongs to (no AI call, nothing generic pasted):

  1. the student's mistake       what they answered, and the sentence completed with it
  2. the correct answer
  3. a specific explanation      the question's own explanation when it has one; otherwise the unit rule that fits the question best
  4. a relevant example          the unit example sentence closest to the correct answer
  5. a new practice question     another question from the same unit, not the one just missed

Level exams get none of this (the exam must stay independent), and the practice question can be checked with POST /questions/{id}/check."""
import re

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Lesson, Module, Question
from app.models.enums import ContentBlockType as B, QuestionType as Q
from app.services import grading

STOP = {"the", "a", "an", "to", "of", "and", "is", "are", "was", "were", "in", "on", "at", "for", "with", "it", "he", "she", "i", "you", "we", "they",
        "my", "your", "his", "her", "do", "does", "did", "be", "this", "that", "as", "or", "but", "not", "no", "yes", "by", "from", "will", "can"}


def _tokens(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z']+", (text or "").lower()) if w not in STOP and len(w) > 1}


def _sentences(text: str, n: int = 2) -> str:
    parts = re.split(r"(?<=[.!?])\s+|\n+", (text or "").strip())
    return " ".join(p.strip() for p in parts if p.strip())[:420] if n == 0 else " ".join([p.strip() for p in parts if p.strip()][:n])


def _unit(db: Session, module: Module) -> dict:
    """Rule blocks, example items and the pool of objective questions of one unit."""
    rules, examples, pool = [], [], []
    for l in sorted(module.lessons, key=lambda l: l.order_index):
        for b in sorted(l.content_blocks, key=lambda b: b.order_index):
            if b.block_type == B.rule and b.body_en and (b.heading or "").lower() not in ("common mistakes", "examples", "how to learn these words"):
                rules.append(b)
            elif b.block_type == B.example and b.data:
                examples += [i for i in b.data.get("items", []) if isinstance(i, dict) and i.get("en")]
        for e in l.exercises:
            pool += [q for q in e.questions if grading.is_objective(q)]
    return {"rules": rules, "examples": examples, "pool": pool}


def _completed(q: Question, answer: str | None) -> str | None:
    """The question sentence with the answer put in the gap (gap-fill and multiple choice with a blank)."""
    if answer and "___" in (q.prompt or ""):
        return q.prompt.replace("___", answer, 1)
    return None


def _best(items, key_tokens: set[str], text_of):
    scored = [(len(key_tokens & _tokens(text_of(i))), -n, i) for n, i in enumerate(items)]
    scored = [s for s in scored if s[0] > 0]
    return max(scored, key=lambda s: (s[0], s[1]))[2] if scored else None


def build(db: Session, q: Question, lesson: Lesson, given: str | None, correct: str | None, cache: dict) -> dict | None:
    if q.question_type not in grading.OBJECTIVE_KEYED | grading.OBJECTIVE_TEXT or lesson.module is None:
        return None
    module = lesson.module
    skill = getattr(lesson.skill, "value", lesson.skill)
    if skill in ("reading", "listening"):  # a comprehension question: point back to the text or recording instead of a grammar rule
        where = "text" if skill == "reading" else "recording"
        return {"mistake_en": f"You chose “{given or '—'}”; the correct answer is “{correct}”.",
                "mistake_mn": f"Та «{given or '—'}» гэж сонгосон; зөв хариулт «{correct}».",
                "explanation_en": q.explanation_en or f"Go back to the {where} and find the sentence that answers this question. The answer is “{correct}”; "
                                                      f"underline the words in the question that appear in the {where}.",
                "explanation_mn": q.explanation_mn, "rule_heading": None, "example": None, "practice": None}
    unit = cache.get(module.id) or cache.setdefault(module.id, _unit(db, module))
    key = _tokens(correct or "") | _tokens(q.prompt)
    wrong_full = _completed(q, given)
    right_full = _completed(q, correct)
    if q.question_type == Q.error_correction:
        mistake_en = f"Your answer: “{given or '—'}”. The sentence to correct was: “{q.prompt}”."
        mistake_mn = f"Таны хариулт: «{given or '—'}». Засах ёстой өгүүлбэр: «{q.prompt}»."
    elif wrong_full:
        mistake_en = f"You wrote “{given or '—'}”, which gives: “{wrong_full.rstrip('.')}.” That does not fit here."
        mistake_mn = f"Та «{given or '—'}» гэж бичсэн: «{wrong_full.rstrip('.')}.» Энд тохирохгүй."
    else:
        mistake_en = f"You chose “{given or '—'}”; the correct answer is “{correct}”."
        mistake_mn = f"Та «{given or '—'}» гэж сонгосон; зөв хариулт «{correct}»."
    rule = _best(unit["rules"], key, lambda b: f"{b.heading or ''} {b.body_en}") or (unit["rules"][0] if unit["rules"] else None)
    parts = []
    if q.explanation_en:
        parts.append(q.explanation_en)
    if rule is not None:
        parts.append(f"{rule.heading + ': ' if rule.heading else ''}{_sentences(rule.body_en)}")
    explanation_en = " ".join(parts) or None
    explanation_mn = " ".join(p for p in (q.explanation_mn, _sentences(rule.body_mn) if rule is not None and rule.body_mn else None) if p) or None
    example = _best(unit["examples"], key, lambda i: i.get("en", "")) or (unit["examples"][0] if unit["examples"] else None)
    if right_full and not example:
        example = {"en": right_full, "mn": None}
    candidates = [p for p in unit["pool"] if p.id != q.id and p.exercise_id != q.exercise_id and p.prompt != q.prompt]
    candidates = candidates or [p for p in unit["pool"] if p.id != q.id and p.prompt != q.prompt]
    nxt = _best(candidates, _tokens(q.prompt) | key, lambda p: p.prompt) or (candidates[0] if candidates else None)
    return {
        "mistake_en": mistake_en, "mistake_mn": mistake_mn, "explanation_en": explanation_en, "explanation_mn": explanation_mn,
        "rule_heading": rule.heading if rule is not None else None,
        "example": {"en": example["en"], "mn": example.get("mn")} if example else None,
        "practice": ({"question_id": str(nxt.id), "prompt": nxt.prompt, "question_type": nxt.question_type.value,
                      "options": [{"key": o["key"], "text": o["text"]} for o in (nxt.options or [])] or None} if nxt else None),
    }


def check(db: Session, q: Question, response: dict) -> dict:
    """Grade the practice question shown with the feedback. Nothing is recorded: it is extra practice."""
    ok = grading.grade(q, response)
    return {"is_correct": bool(ok), "correct_answer": grading.display_answer(q), "explanation_en": q.explanation_en, "explanation_mn": q.explanation_mn}
