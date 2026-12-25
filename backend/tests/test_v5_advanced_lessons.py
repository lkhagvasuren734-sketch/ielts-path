"""The C1 and C2 rewrites keep IDs and answer keys, follow the teacher-voice standard and can be applied twice."""
import re
from collections import Counter

import pytest
from sqlalchemy import select

from app.models import Course, Exercise, Lesson, LessonContent, Module
from app.models.enums import QuestionType
from app.seed.v5_advanced_lessons import COURSES, apply_advanced_lessons, challenges, check, entries
from app.seed.v5_corrections import apply_corrections
from app.services.grading import grade

STOCK = re.compile(r"let's dive|unlock your|delve|embark|seamless|game.changer|in today's world|it is important to note|—", re.I)
CYRILLIC = re.compile(r"[\u0400-\u04ff]")
QUOTE = re.compile(r"(?<!\w)'([^']+(?:'(?:s|t|d|ll|re|ve|m)\b[^']*)*)'(?!\w)")


def texts(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, (dict, list)):
        for v in value.values() if isinstance(value, dict) else value:
            yield from texts(v)


def test_entries_only_change_english_wording():
    for e in entries():
        check(e)
        assert "listen" not in e["lesson"] and e["lesson"] != "level-exam" and e["changes"], e
        for change in e["changes"].values():
            assert change["old"] != change["new"], e
            for text in texts(change["new"]):
                assert text.strip() and not STOCK.search(text) and not CYRILLIC.search(text), text
    for text in texts(challenges()):
        assert text.strip() and not STOCK.search(text) and not CYRILLIC.search(text), text


def test_check_refuses_other_fields_courses_and_keys():
    good = {"kind": "question", "course": "general-c1", "unit": "u", "lesson": "l", "exercise": "e", "prompt": "p"}
    a, b = {"key": "a", "text": "x"}, {"key": "b", "text": "y"}
    check({**good, "changes": {"options": {"old": [a, b], "new": [b, a]}}})
    for bad in ({"changes": {"correct_answer": {}}}, {"changes": {"explanation_mn": {}}}, {"course": "general-b2", "changes": {}},
                {"changes": {"options": {"old": [a, b], "new": [a]}}}):
        with pytest.raises(ValueError):
            check({**good, **bad})


def rows(db):
    kept, shown = {}, {}
    where = Course.slug.in_(COURSES)
    for ex in db.scalars(select(Exercise).join(Lesson).join(Module).join(Course).where(where)):
        if ex.title == "Challenge":
            continue
        recorded = ex.audio_transcript is not None or ex.audio_url is not None
        kept[ex.id] = (ex.title, ex.audio_transcript, ex.audio_url, ex.data, ex.order_index,
                       (ex.passage, ex.instructions_en, ex.instructions_mn) if recorded else None,
                       [(q.id, q.order_index, q.question_type, q.correct_answer, sorted(o["key"] for o in q.options or []), q.points,
                         (q.prompt, q.options, q.explanation_en) if recorded else None) for q in ex.questions])
        shown[ex.id] = ex
    for b in db.scalars(select(LessonContent).join(Lesson).join(Module).join(Course).where(where)):
        kept[b.id] = (b.block_type, b.order_index, b.heading, b.transcript, b.media_url)
    return kept, shown


def test_applies_once_to_the_seeded_lessons(db):
    from app.seed import run as seed_run
    seed_run.run()
    before, exercises = rows(db)
    changed, added, not_found = apply_advanced_lessons(db)
    db.flush()
    db.expire_all()
    assert not_found == [] and changed == len(entries()) and added == len(challenges()) == 32
    assert rows(db)[0] == before

    rewritten = {(e["unit"], e["lesson"], e["exercise"]) for e in entries() if e["kind"] == "question"}
    first, total = Counter(), Counter()
    for ex in exercises.values():
        unit = ex.lesson.module.slug
        if (unit, ex.lesson.slug, ex.title) not in rewritten:
            continue
        prompts = [q.prompt for q in ex.questions]
        assert len(set(prompts)) == len(prompts), (unit, ex.title)
        for q in ex.questions:
            assert not CYRILLIC.search(q.prompt + (q.explanation_en or "")), q.prompt
            if q.question_type not in (QuestionType.open_writing, QuestionType.open_speaking):
                assert q.explanation_en, (unit, q.prompt)
            options = [o["text"] for o in q.options or []]
            assert len(set(options)) == len(options), q.prompt
            if q.question_type == QuestionType.true_false_not_given:
                right = next(o["text"] for o in q.options if o["key"] == q.correct_answer["key"])
                assert q.explanation_en.startswith(right + "."), q.prompt
            elif options:
                total[unit[:2]] += 1
                first[unit[:2]] += q.options[0]["key"] == q.correct_answer["key"]
            if ex.passage:  # an explanation may only quote what the student has read
                for quote in QUOTE.findall(q.explanation_en or ""):
                    assert quote.strip(".,?!").lower() in ex.passage.lower(), quote
    assert all(first[u] < 0.45 * total[u] for u in ("c1", "c2")), (first, total)

    for ex in db.scalars(select(Exercise).where(Exercise.title == "Challenge")):
        assert len(ex.questions) == 5 and ex.order_index == max(e.order_index for e in ex.lesson.exercises)
        for q in ex.questions:
            if q.options:
                assert [grade(q, {"key": o["key"]}) for o in q.options].count(True) == 1
            else:
                assert all(grade(q, {"text": a}) for a in q.correct_answer["accepted"]) and not grade(q, {"text": q.prompt})

    assert apply_corrections(db).changed == 0
    assert apply_advanced_lessons(db) == (0, 0, [])
    # an edit made in the admin area afterwards is reported, not overwritten
    ex = db.scalar(select(Exercise).where(Exercise.title == "Challenge").limit(1))
    ex.questions[0].prompt = "Edited by the owner"
    db.flush()
    assert len(apply_advanced_lessons(db)[2]) == 1 and ex.questions[0].prompt == "Edited by the owner"
