"""The A0 to B2 rewrites change wording only, follow the teacher-voice standard and can be applied twice."""
import re

from sqlalchemy import select

from app.models import Course, Exercise, Lesson, LessonContent, Module
from app.seed.v5_apply import records
from app.seed.v5_corrections import apply_corrections
from app.seed.v5_level_lessons import apply_level_lessons, entries
from app.seed.v5_pilot_lessons import ALLOWED

WITH_MN = ("general-a0", "general-a1", "general-a2", "general-b1")
COURSES = (*WITH_MN, "general-b2")  # B2 is shown in English only (app/services/mn_policy.py)
STOCK = re.compile(r"let's dive|unlock your|delve|embark|seamless|game.changer|in today's world|it is important to note|—", re.I)
MIXED = re.compile(r"[A-Za-z][\u0400-\u04ff]|[\u0400-\u04ff][A-Za-z]")


def texts(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, (dict, list)):
        for v in value.values() if isinstance(value, dict) else value:
            yield from texts(v)


def test_entries_only_change_wording():
    for e in entries():
        assert e["course"] in COURSES and "listen" not in e["lesson"]
        assert e["changes"] and set(e["changes"]) <= ALLOWED[e["kind"]]
        for change in e["changes"].values():
            assert change["old"] != change["new"], e
            for text in texts(change["new"]):
                assert text.strip() and not STOCK.search(text) and not MIXED.search(text), text


def rows(db):
    """The A0 to B2 lessons: what must stay, and the text a student reads."""
    kept, shown = {}, {}
    where = Course.slug.in_(COURSES)
    for ex in db.scalars(select(Exercise).join(Lesson).join(Module).join(Course).where(where)):
        recorded = ex.audio_transcript is not None or ex.audio_url is not None
        kept[ex.id] = (ex.title, ex.audio_transcript, ex.audio_url, ex.data, ex.order_index,
                       (ex.passage, ex.instructions_en, ex.instructions_mn) if recorded else None,
                       [(q.id, q.order_index, q.correct_answer, [o["key"] for o in q.options or []], q.points,
                         (q.prompt, q.options, q.explanation_en) if recorded else None) for q in ex.questions])
        shown[ex.id] = ex
    for b in db.scalars(select(LessonContent).join(Lesson).join(Module).join(Course).where(where)):
        kept[b.id] = (b.block_type, b.order_index, b.transcript, b.media_url)
    return kept, shown


def repair_seeded_readings(db):
    """Give the local seed the repaired passages. It has no copy of the extra questions that production has."""
    for repair in records():
        ex = db.scalars(select(Exercise).join(Lesson).join(Module).join(Course).where(
            Course.slug == repair["course"], Module.slug == repair["unit"], Lesson.slug == "read-it",
            Exercise.skill == "reading")).one()
        ex.passage = repair["passage"]
        by_order = {q.order_index: q for q in ex.questions}
        for spec in repair["questions"]:
            if q := by_order.get(spec["order"]):
                q.prompt, q.explanation_en = spec["new"], spec["explanation"]
    db.flush()


def test_applies_once_to_the_seeded_lessons(db):
    from app.seed import run as seed_run
    seed_run.run()  # the full seed: the rewrites were written against its final text
    repair_seeded_readings(db)  # as in a release run: reading repairs and corrections come first
    apply_corrections(db)
    db.flush()
    before, exercises = rows(db)
    changed, not_found = apply_level_lessons(db)
    db.flush()
    db.expire_all()
    assert not_found == [] and changed == len(entries())
    assert rows(db)[0] == before
    # every rewritten explanation and card is there in Mongolian too up to B1, and no exercise asks the same thing twice
    rewritten = {e["changes"]["explanation_en"]["new"] for e in entries() if "explanation_en" in e["changes"]}
    assert all(q.explanation_mn for ex in exercises.values() if ex.lesson.module.course.slug in WITH_MN
               for q in ex.questions if q.explanation_en in rewritten)
    for ex in exercises.values():
        choices = [(q.prompt, sorted(o["text"] for o in q.options or []), q.correct_answer) for q in ex.questions]
        assert all(choices.count(c) == 1 for c in choices), ex.title
        for q in ex.questions:
            options = [o["text"].strip() for o in q.options or []]
            assert len(set(options)) == len(options), q.prompt
    # a later release run repeats the corrections first; neither list may undo the other
    assert apply_corrections(db).changed == 0
    assert apply_level_lessons(db) == (0, [])
