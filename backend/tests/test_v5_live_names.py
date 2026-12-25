"""The live site renamed some characters differently from the seed files. V5 must reach those texts too, and no recording."""
from sqlalchemy import select

from app.models import Exercise, Lesson, Module
from app.seed.readings import sync_readings
from app.seed.v5_level_lessons import apply_level_lessons
from app.seed.v5_names import NAMES, align_names, aligned, kept_lessons
from app.seed.v5_pilot_lessons import is_known

LIVE = {new: old for old, new in NAMES.items()}


def lesson(db, unit, slug):
    return db.scalar(select(Lesson).join(Module).where(Module.slug == unit, Lesson.slug == slug))


def test_whole_names_only():
    assert aligned("Jake's bag, Megan and Jakes") == "Ben's bag, Sarah and Jakes"
    assert aligned({"items": [{"en": "Ruby", "mn": "Жэйкийн машин"}]}) == {"items": [{"en": "Anna", "mn": "Бенийн машин"}]}


def test_live_names_get_the_reviewed_text(db, seeded):
    sync_readings(db)
    db.commit()
    ex = lesson(db, "a0-hello-be", "read-it").exercises[0]
    first = ex.passage
    ex.passage = first.replace("Anna", LIVE["Anna"])
    for q in ex.questions:
        q.prompt = q.prompt.replace("Anna", LIVE["Anna"])
    recorded = db.scalar(select(Exercise).join(Lesson).join(Module).where(Exercise.audio_transcript.is_not(None), Module.slug.like("a1-%")))
    recorded.questions[0].prompt = "Where is Jake?"
    unit, slug = "b1-question-tags", "read-it"
    assert (unit, slug) in kept_lessons()
    lesson(db, unit, slug).exercises[0].passage = "Jake is here."
    db.commit()

    assert align_names(db) > 1
    db.flush()
    assert align_names(db) == 0
    assert ex.passage == first and all("Ruby" not in q.prompt for q in ex.questions)
    assert recorded.questions[0].prompt == "Where is Jake?"
    assert lesson(db, unit, slug).exercises[0].passage == "Jake is here."
    _, missing = apply_level_lessons(db)
    assert not [m for m in missing if m.startswith("a0-hello-be/read-it")]
    assert "Our class is small" in ex.passage


def test_an_edited_text_is_still_left_alone():
    change = {"old": "Ben is here.", "new": "Here is Ben.", "also": ["Ben's here."]}
    assert all(is_known(v, change) for v in ("Ben is here.", "Jake is here.", "Here is Ben.", "Ben's here."))
    assert not is_known("Ben is at home.", change)
