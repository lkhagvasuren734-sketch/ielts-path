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


def is_objective(q: Question) -> bool:
    return q.question_type in OBJECTIVE_KEYED or q.question_type in OBJECTIVE_TEXT


def grade(q: Question, response: dict) -> bool | None:
    """True/False for objective questions, None for open tasks (scored by AI or teacher)."""
    ca = q.correct_answer or {}
    if q.question_type in OBJECTIVE_KEYED:
        return str(response.get("key", "")).strip().lower() == str(ca.get("key", "")).lower()
    if q.question_type in OBJECTIVE_TEXT:
        given = normalize(str(response.get("text", "")))
        return bool(given) and any(given == normalize(a) for a in ca.get("accepted", []))
    return None


def display_answer(q: Question) -> str | None:
    ca = q.correct_answer or {}
    if "key" in ca:
        opt = next((o for o in (q.options or []) if o.get("key") == ca["key"]), None)
        return opt["text"] if opt else ca["key"]
    if ca.get("accepted"):
        return ca["accepted"][0]
    return None
