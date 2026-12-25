"""C1 and C2 lessons in the approved teacher voice, with harder questions (docs/V5_HUMANISATION_STANDARD.md).

v5_lessons_c1.json and v5_lessons_c2.json use the format of v5_pilot_lessons.json: exact old wording -> new wording. B2 to C2
lessons are shown in English only, so the entries hold no Mongolian. A difference in the hidden Mongolian text never blocks an
entry, and that text is emptied when the English it translated is replaced. Options may change their order, because the app shows
them in the stored order; the keys and the right answer stay.

v5_challenges.json adds one exercise of five harder questions to the practice lesson of each grammar unit. Nothing existing is
moved, and a challenge that was edited after it was added is left alone.

Listening lessons, recordings, answer keys and level exams are never written.
"""
import json
from collections import defaultdict
from pathlib import Path

from app.seed.v5_names import aligned
from app.seed.v5_pilot_lessons import ALLOWED, _candidates, label
from app.services.mn_policy import scrub

COURSES = ("general-c1", "general-c2")
TRANSLATION = {"body_en": "body_mn", "instructions_en": "instructions_mn", "prompt": "prompt_mn", "explanation_en": "explanation_mn"}


def _load(name: str) -> list[dict]:
    return json.loads(Path(__file__).with_name(name).read_text(encoding="utf-8"))


def entries() -> list[dict]:
    return _load("v5_lessons_c1.json") + _load("v5_lessons_c2.json")


def challenges() -> list[dict]:
    return _load("v5_challenges.json")


def check(entry: dict) -> None:
    extra = {f for f in entry["changes"] if f.endswith("_mn")} | set(entry["changes"]) - ALLOWED[entry["kind"]]
    if extra or entry["course"] not in COURSES:
        raise ValueError(f"Not allowed in a C1 or C2 rewrite: {sorted(extra) or entry['course']} in {label(entry)}")
    options = entry["changes"].get("options")
    if options and sorted(o["key"] for o in options["old"]) != sorted(o["key"] for o in options["new"]):
        raise ValueError("Option keys must stay the same: " + label(entry))


def _english(value):
    """The value without its Mongolian fields; an empty text and a missing one are the same."""
    if isinstance(value, dict):
        return {k: _english(v) for k, v in scrub(value).items() if v is not None and k != "mn" and not k.endswith("_mn")}
    if isinstance(value, list):
        return [_english(v) for v in value]
    return value or None


def _state(row, entry: dict) -> str | None:
    """'old' or 'new' when the row holds the reviewed wording, or a mix of the two; None when somebody else has edited it."""
    current = {f: _english(getattr(row, f)) for f in entry["changes"]}
    if all(current[f] == _english(c["new"]) for f, c in entry["changes"].items()):
        return "new"
    if "generated" in entry and (row.body_en or "").split("\n")[0] == entry["generated"]:
        return "old"  # objectives generated from the unit's headings: their later lines differ between databases
    if all(current[f] in (_english(c["old"]), _english(c["new"])) or aligned(current[f]) == _english(c["old"]) for f, c in entry["changes"].items()):
        return "old"
    return None


def _rewrite(row, entry: dict) -> None:
    for name, change in entry["changes"].items():
        if _english(getattr(row, name)) == _english(change["new"]):
            continue
        setattr(row, name, change["new"])
        if name in TRANSLATION:
            setattr(row, TRANSLATION[name], None)


def _add_challenge(lesson, spec: dict) -> bool | None:
    """True when added, False when it is already there unchanged, None when it was edited later."""
    from app.models import Exercise, Question
    from app.models.enums import ExerciseType, QuestionType

    same = [e for e in lesson.exercises if e.title == spec["title"]]
    if same:
        stored = [(q.prompt, q.options, q.correct_answer, q.explanation_en) for e in same for q in e.questions]
        reviewed = [(q["prompt"], q.get("options"), q["answer"], q["explanation"]) for q in spec["questions"]]
        return False if stored == reviewed else None
    lesson.exercises.append(Exercise(
        title=spec["title"], instructions_en=spec["instructions"], exercise_type=ExerciseType.mixed_review, skill=lesson.skill,
        order_index=max((e.order_index for e in lesson.exercises), default=-1) + 1,
        questions=[Question(order_index=i, question_type=QuestionType(q["type"]), prompt=q["prompt"], options=q.get("options"),
                            correct_answer=q["answer"], explanation_en=q["explanation"], difficulty=4)
                   for i, q in enumerate(spec["questions"])]))
    return True


def apply_advanced_lessons(db) -> tuple[int, int, list[str]]:
    """Returns (rows changed, challenges added, labels of entries whose wording was not found)."""
    from sqlalchemy import select

    from app.models import Course, Lesson, Module

    def find(course: str, unit: str, slug: str):
        lesson = db.scalar(select(Lesson).join(Module).join(Course).where(
            Course.slug == course, Module.slug == unit, Lesson.slug == slug))
        if lesson is not None and lesson.skill.value == "listening":
            raise ValueError(f"Listening lessons are locked: {unit}/{slug}")
        return lesson

    by_lesson = defaultdict(list)
    for entry in entries():
        check(entry)
        by_lesson[entry["course"], entry["unit"], entry["lesson"]].append(entry)
    changed, added, unmatched = 0, 0, []
    for where, group in by_lesson.items():
        lesson = find(*where)
        for entry in group:
            found = [(r, s) for r in (_candidates(lesson, entry) if lesson is not None else []) if (s := _state(r, entry))]
            if len(found) != 1:
                unmatched.append(label(entry))
            elif found[0][1] == "old":
                _rewrite(found[0][0], entry)
                changed += 1
    for spec in challenges():
        lesson = find(spec["course"], spec["unit"], spec["lesson"])
        result = _add_challenge(lesson, spec) if lesson is not None else None
        added += bool(result)
        if result is None:
            unmatched.append(f"{spec['unit']}/{spec['lesson']}: {spec['title']}")
    return changed, added, unmatched
