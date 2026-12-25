"""Spread the right answers of the B1 and B2 choice questions over the option positions.

In these lessons the first option was right in about six questions out of ten, so a student could guess. The app shows options
in the stored order, without letters. Only that order changes here: every option keeps its key and text, and the answer key
stays, so saved answers and results stay correct.

The new order comes from the question's place in the course, not from chance, so a second run changes nothing.
"""
import hashlib
import re
from collections import Counter

COURSES = ("general-b1", "general-b2")
FIXED_TEXT = re.compile(r"\d|(all|none|both|neither|either) of (the above|these|them)\b|(true|false|yes|no|correct|incorrect|not given)$", re.I)


def _rank(*parts) -> str:
    return hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()


def _texts(q) -> tuple[str, ...]:
    return tuple(sorted(o["text"] for o in q.options))


def movable(questions: list) -> list:
    """The choice questions whose order carries no meaning. Numbers, "all of these" and Yes / No keep their order, and so does a
    list that several questions of the exercise share, such as who / which / where."""
    choice = [q for q in questions if q.question_type.value == "mcq" and q.options]
    uses = Counter(_texts(q) for q in choice)
    return [q for q in choice if uses[_texts(q)] == 1 and not any(FIXED_TEXT.match(o["text"].strip()) for o in q.options)]


def reordered(options: list[dict], answer: str, position: int, seed: str) -> list[dict]:
    """The options with the right one at this position, and the others in a fixed mixed order."""
    others = sorted((o for o in options if o["key"] != answer), key=lambda o: _rank(seed, o["key"]))
    right = next(o for o in options if o["key"] == answer)
    return [*others[:position], right, *others[position:]]


def mix_exercise(questions: list, seed: str) -> tuple[int, list]:
    """Returns (questions changed, questions without a usable answer key). Each position is right about equally often."""
    changed, broken, by_size = 0, [], {}
    for q in movable(questions):
        keys = [o["key"] for o in q.options]
        if len(set(keys)) == len(keys) and (q.correct_answer or {}).get("key") in keys:
            by_size.setdefault(len(keys), []).append(q)
        else:
            broken.append(q)
    for size, group in by_size.items():
        start = int(_rank(seed, size), 16) % size
        for i, q in enumerate(sorted(group, key=lambda q: _rank(seed, q.order_index))):
            new = reordered(q.options, q.correct_answer["key"], (start + i) % size, f"{seed}|{q.order_index}")
            if new != q.options:
                q.options = new
                changed += 1
    return changed, broken


def mix_answer_order(db) -> tuple[int, list[str]]:
    """Returns (questions changed, labels of questions that could not be read). Listening lessons, exercises with a recording and
    the level exams, whose answers are already spread, are left alone."""
    from sqlalchemy import select
    from sqlalchemy.orm import selectinload

    from app.models import Course, Exercise, Lesson, Module

    changed, unmatched = 0, []
    rows = db.execute(select(Module.slug, Lesson).join(Lesson, Lesson.module_id == Module.id).join(Course, Module.course_id == Course.id)
                      .where(Course.slug.in_(COURSES), Lesson.slug != "level-exam")
                      .options(selectinload(Lesson.exercises).selectinload(Exercise.questions)))
    for unit, lesson in rows:
        if lesson.skill.value == "listening":
            continue
        for ex in lesson.exercises:
            if ex.audio_transcript is None and ex.audio_url is None:
                moved, broken = mix_exercise(ex.questions, f"{unit}/{lesson.slug}/{ex.order_index}")
                changed += moved
                unmatched += [f"{unit}/{lesson.slug}: {ex.title} / {q.prompt[:60]}" for q in broken]
    return changed, unmatched
