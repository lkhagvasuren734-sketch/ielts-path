"""Reading lessons added to the general-English units by seed.readings.sync_readings."""
from sqlalchemy import select

from app.models import Course
from app.seed.readings import _extras, sync_readings
from app.seed.readings_a1 import READINGS


def _a1(db):
    return db.scalar(select(Course).where(Course.slug == "general-a1"))


def test_every_a1_unit_gets_a_reading_before_its_final_lesson(db, seeded):
    assert sync_readings(db) >= len(READINGS)
    db.commit()
    db.expire_all()
    for m in _a1(db).modules:
        lessons = sorted(m.lessons, key=lambda l: l.order_index)
        slugs = [l.slug for l in lessons]
        assert slugs.count("read-it") <= 1
        if m.slug in READINGS or m.slug.startswith(("a1-past", "a1-comp", "a1-going", "a1-ee")):
            assert "read-it" in slugs, m.slug
        if "read-it" in slugs:
            assert slugs.index("read-it") < len(slugs) - 1, m.slug  # the unit check stays last
            ex = next(l for l in lessons if l.slug == "read-it").exercises[0]
            assert ex.passage and len(ex.questions) >= 4
        assert len({l.order_index for l in lessons}) == len(lessons)  # order numbers stay unique


def test_reading_sync_is_idempotent(db, seeded):
    sync_readings(db)
    db.commit()
    assert sync_readings(db) == 0


def test_every_a2_unit_gets_a_reading(db, seeded):
    from app.seed.readings_a2 import READINGS as A2
    sync_readings(db)
    db.commit()
    db.expire_all()
    course = db.scalar(select(Course).where(Course.slug == "general-a2"))
    have = {m.slug for m in course.modules if any(l.slug == "read-it" for l in m.lessons)}
    assert set(A2) <= have
    for m in course.modules:
        if m.slug in A2:
            slugs = [l.slug for l in sorted(m.lessons, key=lambda l: l.order_index)]
            assert slugs.index("read-it") < len(slugs) - 1


def test_every_b1_unit_gets_a_reading(db, seeded):
    from app.seed.readings_b1 import READINGS as B1
    sync_readings(db)
    db.commit()
    db.expire_all()
    course = db.scalar(select(Course).where(Course.slug == "general-b1"))
    have = {m.slug for m in course.modules if any(l.slug == "read-it" for l in m.lessons)}
    assert set(B1) <= have


def test_every_b2_unit_gets_a_reading(db, seeded):
    from app.seed.readings_b2 import READINGS as B2
    sync_readings(db)
    db.commit()
    db.expire_all()
    course = db.scalar(select(Course).where(Course.slug == "general-b2"))
    have = {m.slug for m in course.modules if any(l.slug == "read-it" for l in m.lessons)}
    assert set(B2) <= have


def test_every_c1_c2_unit_gets_a_reading(db, seeded):
    from app.seed.readings_c1 import READINGS as C1
    from app.seed.readings_c2 import READINGS as C2
    sync_readings(db)
    db.commit()
    db.expire_all()
    for slug, R in (("general-c1", C1), ("general-c2", C2)):
        course = db.scalar(select(Course).where(Course.slug == slug))
        have = {m.slug for m in course.modules if any(l.slug == "read-it" for l in m.lessons)}
        assert set(R) <= have, set(R) - have


def test_b1_c2_readings_are_longer_and_have_not_given(db, seeded):
    sync_readings(db)
    db.commit()
    db.expire_all()
    for slug in ("general-b1", "general-b2", "general-c1", "general-c2"):
        course = db.scalar(select(Course).where(Course.slug == slug))
        n = 0
        extra = _extras()[slug]
        for m in course.modules:
            lesson = next((l for l in m.lessons if l.slug == "read-it"), None)
            if lesson is None or m.slug not in extra:
                continue
            ex = lesson.exercises[0]
            n += 1
            assert len(ex.passage.split()) >= 150, (m.slug, len(ex.passage.split()))
            answers = [q.correct_answer["key"] for q in ex.questions if q.question_type.value == "true_false_not_given"]
            assert "c" in answers, m.slug          # a Not Given answer
            assert len(ex.questions) >= 7
        assert n > 0
    # idempotent
    before = sum(len(l.exercises[0].questions) for m in course.modules for l in m.lessons if l.slug == "read-it")
    sync_readings(db); db.commit(); db.expire_all()
    after = sum(len(l.exercises[0].questions) for m in db.scalar(select(Course).where(Course.slug == "general-c2")).modules for l in m.lessons if l.slug == "read-it")
    assert before == after


def test_a1_core_path_hides_overlaps_once(db, seeded):
    from app.models import AppSetting
    from app.seed.core_path import A1_HIDDEN, sync_core_path
    n = sync_core_path(db)
    db.commit()
    course = db.scalar(select(Course).where(Course.slug == "general-a1"))
    published = [m for m in course.modules if m.is_published]
    assert n == len(A1_HIDDEN) and len(published) == 30
    assert db.get(AppSetting, "a1_core_path_v1") is not None
    # an admin republishing a unit is respected on later runs
    hidden = next(m for m in course.modules if m.slug == "a1-imperatives")
    hidden.is_published = True
    db.commit()
    assert sync_core_path(db) == 0 and hidden.is_published


def test_v5_deduplication_preserves_distinct_text_and_intentional_short_repetition():
    from app.seed.readings import _dedupe_reading_passage, _extend
    para = "This is a distinct, substantial paragraph that must occur only once."
    original = "Yes.\n\nYes.\n\n" + para
    assert _dedupe_reading_passage(original) == original
    assert _dedupe_reading_passage(original + "\n\n" + para) == original
    title, passage, questions, appended = _extend(("Title", original, []), (para, "Not stated", "True statement"))
    assert title == "Title" and passage == original and appended == para
    assert len(questions) == 2


def test_v5_repairs_existing_duplicate_without_replacing_questions(db, seeded):
    from app.seed.readings import _dedupe_reading_passage
    sync_readings(db)
    db.commit()
    course = db.scalar(select(Course).where(Course.slug == "general-b1"))
    module = next(m for m in course.modules if m.slug == "present-perfect")
    lesson = next(l for l in module.lessons if l.slug == "read-it")
    ex = lesson.exercises[0]
    original = _dedupe_reading_passage(ex.passage)
    extra = _extras()["general-b1"]["present-perfect"][0]
    assert extra in original and ex.audio_transcript is None and ex.audio_url is None
    before_ids = [q.id for q in ex.questions]
    ex.passage = original + "\n\n" + extra
    db.commit()
    sync_readings(db)
    db.commit()
    db.refresh(ex)
    assert ex.passage == original
    assert [q.id for q in ex.questions] == before_ids
    assert ex.audio_transcript is None and ex.audio_url is None
    sync_readings(db)
    db.commit()
    assert ex.passage == original
