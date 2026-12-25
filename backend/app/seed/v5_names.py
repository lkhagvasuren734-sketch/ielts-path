"""Give the characters on the live site the names that the V5 lessons were reviewed with.

An older release renamed some characters in the stored lessons, and later seed files settled on other names. So the live site
says "Jake" where the reviewed text says "Ben", and a passage could keep one name while its questions got the other. This runs
before the V5 lesson texts. Listening lessons and anything with a recording keep their names, and so do the reading passages
in v5_reading_repairs.json, whose reviewed wording uses the live names.
"""
import json
import re
from pathlib import Path

NAMES = {"Jake": "Ben", "Megan": "Sarah", "Ruby": "Anna", "Owen": "John", "Grace": "Jane"}
MONGOLIAN = {"Рубиг": "Анныг", "Жэйк": "Бен", "Меган": "Сара"}  # stems: endings follow the name
_ENGLISH = re.compile(r"\b(" + "|".join(NAMES) + r")\b")
_ANY = re.compile(_ENGLISH.pattern + "|" + "|".join(MONGOLIAN))

FIELDS = {
    "block": ("heading", "body_en", "body_mn", "data"),
    "exercise": ("title", "title_mn", "instructions_en", "instructions_mn", "passage"),
    "question": ("prompt", "prompt_mn", "options", "correct_answer", "explanation_en", "explanation_mn"),
}


def aligned(value):
    """The value with the reviewed names, in every string of a text or JSON value. Option keys are never names."""
    if isinstance(value, str):
        return _ANY.sub(lambda m: NAMES.get(m[0]) or MONGOLIAN[m[0]], value)
    if isinstance(value, list):
        return [aligned(v) for v in value]
    if isinstance(value, dict):
        return {k: aligned(v) for k, v in value.items()}
    return value


def _align_row(row, kind: str) -> int:
    changed = 0
    for name in FIELDS[kind]:
        value = getattr(row, name, None)
        new = aligned(value)
        if new != value:
            setattr(row, name, new)
            changed = 1
    return changed


def kept_lessons() -> set[tuple[str, str]]:
    repairs = json.loads(Path(__file__).with_name("v5_reading_repairs.json").read_text(encoding="utf-8"))
    return {(r["unit"], "read-it") for r in repairs}


def align_names(db) -> int:
    """Returns the number of rows changed. Running it again changes nothing."""
    from sqlalchemy import select
    from sqlalchemy.orm import selectinload

    from app.models import Course, Exercise, Lesson, Module
    from app.models.enums import Track

    keep, changed = kept_lessons(), 0
    rows = db.execute(select(Module.slug, Lesson).join(Lesson, Lesson.module_id == Module.id).join(Course, Module.course_id == Course.id)
                      .where(Course.track == Track.general_english)
                      .options(selectinload(Lesson.content_blocks), selectinload(Lesson.exercises).selectinload(Exercise.questions)))
    for unit, lesson in rows:
        if lesson.skill.value == "listening" or (unit, lesson.slug) in keep:
            continue
        changed += sum(_align_row(b, "block") for b in lesson.content_blocks if b.transcript is None and b.media_url is None)
        for ex in lesson.exercises:
            if ex.audio_transcript is None and ex.audio_url is None:
                changed += _align_row(ex, "exercise") + sum(_align_row(q, "question") for q in ex.questions)
    return changed
