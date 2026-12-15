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
    assert add_listening_lessons(db) == 0 and add_ielts_listening(db) == 0  # idempotent
    # every grammar unit (not vocabulary, not the level exam) of every general course has a listening lesson
    lacking = db.execute(select(Course.slug, Module.slug).join(Module, Module.course_id == Course.id)
                         .where(Course.slug.like("general-%"), ~Module.slug.like("vocab-%"), Module.slug != "level-exam",
                                ~select(Lesson.id).where(Lesson.module_id == Module.id, Lesson.skill == Skill.listening).exists())).all()
    assert not lacking, lacking
    assert _count(db, "ielts-academic") >= 8


def test_new_scripts_parse_into_speakers():
    for slug, (title, script, qs) in _sources().items():
        parts = tts.parse_script(script)
        assert len(parts) >= 1 and len(qs) >= 4, slug


def test_questions_never_depend_on_unspoken_speaker_labels():
    """Speaker labels are not read aloud, so a question may only use a person's name that is spoken in the recording."""
    import re
    roles = {"teacher", "boy", "girl", "man", "woman", "guide", "host", "officer", "customer", "mechanic", "manager", "interviewer", "tutor",
             "caller", "receptionist", "chair", "lecturer", "narrator", "doctor", "director", "designer", "adviser", "analyst", "executive",
             "auditor", "lawyer", "critic", "presenter", "reporter", "spokesman", "student", "member", "assistant", "developer", "mum",
             "waiter", "professor", "singer", "guest", "tourist", "clerk", "speaker", "agent", "radio", "police", "shop", "new", "mr", "mrs", "dr", "seller", "friend", "nurse", "chef", "boss", "grandad"}
    for slug, (title, script, qs) in _sources().items():
        parts = tts.parse_script(script)
        spoken = " ".join(t for _, t in parts)
        names = {w for l, _ in parts for w in re.findall(r"[A-Z][a-z]+", l) if w.lower() not in roles}
        for q in qs:
            text = q["prompt"] + " " + " ".join(o["text"] for o in (q.get("options") or []))
            for n in names:
                if re.search(rf"\b{n}\b", text):
                    assert re.search(rf"\b{n}\b", spoken), f"{slug}: {n} is only a label"


def test_practice_lessons_have_kind_first_titles(seeded, db):
    from app.seed.run import prefix_practice_titles
    prefix_practice_titles(db)
    prefix_practice_titles(db)  # twice: no double prefix
    titles = db.scalars(select(Lesson.title).where(Lesson.slug == "listening-practice")).all()
    assert titles and all(t.startswith("Listening: ") and not t.startswith("Listening: Listening:") for t in titles)
    mn = db.scalars(select(Lesson.title_mn).where(Lesson.slug == "speaking-practice")).all()
    assert mn and all(t.startswith("Ярих: ") for t in mn)
