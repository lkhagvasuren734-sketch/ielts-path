"""Objective answer checking with immediate, bilingual feedback."""
import re
import unicodedata

from app.models import Question
from app.models.enums import QuestionType

OBJECTIVE_KEYED = {QuestionType.mcq, QuestionType.true_false_not_given, QuestionType.yes_no_not_given, QuestionType.matching}
OBJECTIVE_TEXT = {QuestionType.gap_fill, QuestionType.error_correction, QuestionType.transformation, QuestionType.short_answer}
OPEN = {QuestionType.open_writing, QuestionType.open_speaking}


def normalize(text: str) -> str:
    t = unicodedata.normalize("NFKC", text or "").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    t = re.sub(r"\s+", " ", t.strip().lower())
    t = re.sub(r"\s+([,.!?;:])", r"\1", t)
    return t.rstrip(".!?").strip()


# Whole-sentence answers: "isn't" and "is not" are the same correct answer, so a learner may write either.
FULL_SENTENCE = {QuestionType.error_correction, QuestionType.transformation}
_IRREGULAR = {"won't": "will not", "can't": "can not", "cannot": "can not", "shan't": "shall not", "let's": "let us"}
# 's is only opened after these words; after a name it may be possessive (Ben's bag). 'd stays closed: had or would.
_S_WORDS = "he|she|it|that|there|here|what|who|where|when|how"


def long_forms(text: str) -> set[str]:
    """The normalized text with short forms written out. 's gives two readings, "is" and "has"."""
    t = normalize(text)
    for short, full in _IRREGULAR.items():
        t = re.sub(rf"\b{short}\b", full, t)
    t = re.sub(r"\b(\w+)n't\b", r"\1 not", t)
    t = re.sub(r"\bi'm\b", "i am", t)
    for short, full in (("'re", "are"), ("'ve", "have"), ("'ll", "will")):
        t = re.sub(rf"\b(\w+){short}\b", rf"\1 {full}", t)
    return {re.sub(rf"\b({_S_WORDS})'s\b", rf"\1 {verb}", t) for verb in ("is", "has")}


def _same_in_long_form(q: Question, given: str, accepted: list[str]) -> bool:
    prompt = normalize(q.prompt or "")
    if given == prompt or "contract" in prompt or "short form" in prompt:
        return False
    # When the short form is itself the mistake ("Yes, I'm." for "Yes, I am."), only the exact answer counts.
    if any(long_forms(a) & long_forms(prompt) for a in accepted):
        return False
    return any(long_forms(a) & long_forms(given) for a in accepted)


def is_objective(q: Question) -> bool:
    return q.question_type in OBJECTIVE_KEYED or q.question_type in OBJECTIVE_TEXT


def grade(q: Question, response: dict) -> bool | None:
    """True/False for objective questions, None for open tasks (scored by AI or teacher)."""
    ca = q.correct_answer or {}
    if q.question_type in OBJECTIVE_KEYED:
        return str(response.get("key", "")).strip().lower() == str(ca.get("key", "")).lower()
    if q.question_type in OBJECTIVE_TEXT:
        given = normalize(str(response.get("text", "")))
        accepted = ca.get("accepted", [])
        if not given:
            return False
        return any(given == normalize(a) for a in accepted) or (
            q.question_type in FULL_SENTENCE and _same_in_long_form(q, given, accepted))
    return None


def display_answer(q: Question) -> str | None:
    ca = q.correct_answer or {}
    if "key" in ca:
        opt = next((o for o in (q.options or []) if o.get("key") == ca["key"]), None)
        return opt["text"] if opt else ca["key"]
    if ca.get("accepted"):
        return ca["accepted"][0]
    return None
