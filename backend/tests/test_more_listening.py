from sqlalchemy import func, select

from app.models import Course, Lesson, Module
from app.models.enums import Skill
from app.seed.listen_apply import _sources, add_ielts_listening, add_listening_lessons
from app.services import tts


def _count(db, slug):
    return db.scalar(select(func.count()).select_from(Lesson).join(Module).join(Course)
                     .where(Course.slug == slug, Lesson.skill == Skill.listening))


def test_listening_lessons_added_for_every_level(seeded, db):
    assert add_listening_lessons(db) > 0 and add_ielts_listening(db) == 4
    db.flush()
    assert _count(db, "general-a2") >= 11 and _count(db, "general-b1") >= 11
    for lv in ("b2", "c1", "c2"):
        assert _count(db, f"general-{lv}") >= 9
    assert _count(db, "ielts-academic") >= 8
    assert add_listening_lessons(db) == 0 and add_ielts_listening(db) == 0  # idempotent


def test_new_scripts_parse_into_speakers():
    for slug, (title, script, qs) in _sources().items():
        parts = tts.parse_script(script)
        assert len(parts) >= 2 and len(qs) >= 4, slug
