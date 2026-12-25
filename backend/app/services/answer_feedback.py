"""Specific feedback for a wrong objective answer, built from the unit the question belongs to (no AI call, nothing generic pasted):

  1. the student's mistake       what they answered, the sentence completed with it, and the exact difference (see answer_diagnosis)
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
from app.services import answer_diagnosis, grading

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
            # Feedback practice must be answerable without a hidden passage or recording.
            if (getattr(e.skill, "value", e.skill) not in ("reading", "listening")
                    and not e.passage and e.audio_transcript is None and e.audio_url is None):
                pool += [q for q in e.questions if grading.is_objective(q)]
    return {"rules": rules, "examples": examples, "pool": pool}


def _completed(q: Question, answer: str | None) -> str | None:
    """The question sentence with the answer put in the gap (gap-fill and multiple choice with a blank)."""
    if answer and re.search(r"_{2,}", q.prompt or ""):
        # "He ___ (study) all night": the cue in brackets is not part of the finished sentence.
        return re.sub(r"_{2,}(?:\s*\([^)]*\))?", lambda _: answer, q.prompt, count=1)
    return None


def _best(items, key_tokens: set[str], text_of):
    scored = [(len(key_tokens & _tokens(text_of(i))), -n, i) for n, i in enumerate(items)]
    scored = [s for s in scored if s[0] > 0]
    return max(scored, key=lambda s: (s[0], s[1]))[2] if scored else None


def _comprehension_hint(correct: str, skill: str) -> tuple[str, str]:
    """Teach the specific reasoning distinction without fabricating evidence."""
    ans = (correct or "").strip().lower()
    where = "passage" if skill == "reading" else "recording"
    where_mn = "эх" if skill == "reading" else "бичлэг"
    if ans == "not given":
        return (f"The {where} does not establish this statement. Check both agreement and contradiction: if neither is supported, do not infer an answer from outside knowledge.",
                f"{where_mn.capitalize()} энэ мэдэгдлийг батлах эсвэл үгүйсгэх хангалттай мэдээлэл өгөөгүй. Өөрийн мэдлэгээр таамаглахгүй.")
    if ans in ("true", "yes"):
        return (f"Find where the {where} expresses the same meaning or viewpoint. The wording may be different.",
                f"{where_mn.capitalize()} дэх ижил утга, байр суурийг илэрхийлсэн хэсгийг ол. Үг хэллэг өөр байж болно.")
    if ans in ("false", "no"):
        return (f"Find evidence in the {where} that contradicts the statement. Missing information alone is not a contradiction.",
                f"{where_mn.capitalize()} дэх мэдэгдэлтэй зөрж буй баримтыг ол. Мэдээлэл дутуу байх нь дангаараа зөрчил биш.")
    return (f"Return to the relevant part of the {where}. Identify what the question asks for, compare its meaning with the evidence, and check the required answer format.",
            f"{where_mn.capitalize()} дэх холбогдох хэсэгт буцаж, юу асуусныг тодорхойл. Утгыг нотолгоотой харьцуулж, хариултын шаардлагыг шалга.")

def _rank_practice(pool, q, tokens):
    eligible = [p for p in pool if p.id != q.id and p.prompt != q.prompt and p.exercise_id != q.exercise_id]
    same_tag = [p for p in eligible if q.grammar_tag and p.grammar_tag == q.grammar_tag]
    if same_tag:
        same_type = [p for p in same_tag if p.question_type == q.question_type]
        candidates = same_type or same_tag
        return _best(candidates, tokens, lambda p: p.prompt) or candidates[0]
    same_type = [p for p in eligible if p.question_type == q.question_type]
    return _best(same_type, tokens, lambda p: p.prompt)

def _diagnosis(q: Question, given: str | None, correct: str | None, skill: str) -> dict | None:
    if q.question_type in (Q.true_false_not_given, Q.yes_no_not_given):
        return answer_diagnosis.diagnose_not_given(given, correct, skill == "listening")
    if q.question_type in grading.OBJECTIVE_TEXT:
        return answer_diagnosis.diagnose(given, (q.correct_answer or {}).get("accepted", []), q.prompt)
    if q.question_type == Q.mcq and skill == "grammar":
        return answer_diagnosis.diagnose(given, [correct or ""], q.prompt, typed=False)
    return None


def build(db: Session, q: Question, lesson: Lesson, given: str | None, correct: str | None, cache: dict) -> dict | None:
    if q.question_type not in grading.OBJECTIVE_KEYED | grading.OBJECTIVE_TEXT or lesson.module is None:
        return None
    module = lesson.module
    exercise_skill = getattr(q.exercise, "skill", lesson.skill)
    skill = getattr(exercise_skill, "value", exercise_skill)
    diagnosis = _diagnosis(q, given, correct, skill)
    if skill in ("reading", "listening"):  # a comprehension question: point back to the text or recording instead of a grammar rule
        hint_en, hint_mn = _comprehension_hint(correct, skill)
        return {"mistake_en": f"Your answer: “{given or '—'}”.", "mistake_mn": f"Таны хариулт: «{given or '—'}».", "diagnosis": diagnosis,
                "explanation_en": q.explanation_en or hint_en,
                "explanation_mn": q.explanation_mn or hint_mn,
                "rule_heading": None, "example": None, "practice": None}
    unit = cache.get(module.id) or cache.setdefault(module.id, _unit(db, module))
    key = _tokens(correct or "") | _tokens(q.prompt)
    wrong_full = _completed(q, given)
    right_full = _completed(q, correct)
    if wrong_full:
        mistake_en = f"With your answer, the sentence says: “{wrong_full}”"
        mistake_mn = f"Таны хариултаар өгүүлбэр ингэж гарна: «{wrong_full}»"
    elif q.question_type in grading.OBJECTIVE_TEXT:
        mistake_en, mistake_mn = f"You wrote: “{given or '—'}”", f"Таны бичсэн: «{given or '—'}»"
    else:
        mistake_en, mistake_mn = f"You chose “{given or '—'}”.", f"Та «{given or '—'}» гэж сонгосон."
    rule = _best(unit["rules"], key, lambda b: f"{b.heading or ''} {b.body_en}")
    parts = []
    if q.explanation_en:
        parts.append(q.explanation_en)
    if rule is not None and not q.explanation_en:
        parts.append(f"{rule.heading + ': ' if rule.heading else ''}{_sentences(rule.body_en)}")
    explanation_en = " ".join(parts) or None
    explanation_mn = " ".join(p for p in (q.explanation_mn, _sentences(rule.body_mn) if rule is not None and rule.body_mn and not q.explanation_mn else None) if p) or None
    example = {"en": right_full, "mn": None} if right_full else _best(unit["examples"], key, lambda i: i.get("en", ""))
    used = unit.setdefault("used", set())  # a different practice question for each mistake in the exercise
    nxt = _rank_practice([p for p in unit["pool"] if p.id not in used], q, key)
    if nxt:
        used.add(nxt.id)
    return {
        "mistake_en": mistake_en, "mistake_mn": mistake_mn, "diagnosis": diagnosis, "explanation_en": explanation_en, "explanation_mn": explanation_mn,
        "rule_heading": rule.heading if rule is not None and not q.explanation_en else None,
        "example": {"en": example["en"], "mn": example.get("mn")} if example else None,
        "practice": ({"question_id": str(nxt.id), "prompt": nxt.prompt, "question_type": nxt.question_type.value,
                      "options": [{"key": o["key"], "text": o["text"]} for o in (nxt.options or [])] or None} if nxt else None),
    }


def check(db: Session, q: Question, response: dict) -> dict:
    """Grade the practice question shown with the feedback. Nothing is recorded: it is extra practice."""
    ok = grading.grade(q, response)
    return {"is_correct": bool(ok), "correct_answer": grading.display_answer(q), "explanation_en": q.explanation_en, "explanation_mn": q.explanation_mn}
