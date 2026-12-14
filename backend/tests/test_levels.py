"""Level path: units per grammar point, locked levels, and the level exam that moves a student up."""
from sqlalchemy import delete, func, select

from app.models import Course, Exercise, Lesson, LessonProgress, Module, Notification, Question, User
from app.models.enums import ProgressStatus
from app.services.access import utcnow
from tests.conftest import auth_headers, register


def _onboard(client, level="A1"):
    h = auth_headers(register(client))
    client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": level, "target_band": "6.5",
                                                              "daily_study_minutes": 30, "main_objective": "general_english"})
    return h


def _course(db, slug):
    return db.scalar(select(Course).where(Course.slug == slug))


def _correct(db, q):
    dq = db.get(Question, q["id"])
    if dq.correct_answer and "key" in dq.correct_answer:
        return {"question_id": q["id"], "key": dq.correct_answer["key"]}
    return {"question_id": q["id"], "text": dq.correct_answer["accepted"][0]}


def test_a1_has_one_unit_per_grammar_point_and_ends_with_exam(client, db, seeded):
    h = _onboard(client)
    c = client.get("/api/v1/courses/general-a1", headers=h).json()
    slugs = [m["slug"] for m in c["modules"]]
    assert slugs[0] == "be-and-basic-sentences" and slugs[-1] == "level-exam"
    assert {"a1-was-were", "a1-can", "a1-simple-vs-continuous", "present-simple", "present-continuous"} <= set(slugs)
    unit = next(m for m in c["modules"] if m["slug"] == "a1-can")
    assert [l["slug"] for l in unit["lessons"]] == ["rule", "practice", "use-it", "unit-check"]
    # Lesson time alone ≈ 10–40 hours; with vocabulary and mistake review that is 1–2 months at 30 min a day.
    assert 600 <= c["estimated_minutes"] <= 2400
    assert c["level_locked"] is False


def test_next_level_is_locked_until_exam_passed(client, db, seeded):
    h = _onboard(client)
    assert client.get("/api/v1/courses/general-a2", headers=h).json()["level_locked"] is False  # A1-A2 are open to everyone
    a2 = client.get("/api/v1/courses/general-b1", headers=h).json()
    assert a2["level_locked"] is True
    first = a2["modules"][0]["lessons"][0]
    assert first["lock_reason"] == "level_locked"
    r = client.get(f"/api/v1/lessons/{first['id']}", headers=h)
    assert r.status_code == 409 and r.json()["error"]["code"] == "level_locked"
    listed = {c["slug"]: c["level_locked"] for c in client.get("/api/v1/courses", headers=h).json()}
    assert listed["general-a1"] is False and listed["general-a2"] is False and listed["general-b1"] is True and listed["ielts-academic"] is True


def test_passing_level_exam_moves_student_up(client, db, seeded):
    h = _onboard(client)
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    a1 = _course(db, "general-a1")
    exam = None
    for m in a1.modules:
        for l in m.lessons:
            if l.slug == "level-exam":
                exam = l
                db.execute(delete(Exercise).where(Exercise.lesson_id == l.id, Exercise.variant > 1))  # version 1 only here
                continue
            db.add(LessonProgress(user_id=user.id, lesson_id=l.id, status=ProgressStatus.completed, attempts=1,
                                  time_spent_seconds=60, started_at=utcnow(), completed_at=utcnow()))
    db.commit()
    lesson = client.get(f"/api/v1/lessons/{exam.id}", headers=h).json()
    ex = lesson["exercises"][0]
    assert len(ex["questions"]) >= 30
    # Fail first: only half right.
    answers = [_correct(db, q) if i % 2 else {"question_id": q["id"], "key": "zz", "text": "zz"} for i, q in enumerate(ex["questions"])]
    r = client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h, json={"answers": answers}).json()
    assert r["lesson_completed_now"] is False
    assert client.get("/api/v1/courses/general-a2", headers=h).json()["level_locked"] is False
    # Retake and pass.
    r = client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h,
                    json={"answers": [_correct(db, q) for q in ex["questions"]]}).json()
    assert r["lesson_completed_now"] is True and r["level_up"] == "A2"
    a2 = client.get("/api/v1/courses/general-a2", headers=h).json()
    assert a2["level_locked"] is False and a2["modules"][0]["lessons"][0]["locked"] is False
    db.expire_all()
    assert db.get(User, user.id).profile.current_level == "A2"
    assert db.scalar(select(Notification).where(Notification.user_id == user.id, Notification.title_en.like("Level up%")))


def test_placed_students_start_at_their_level(client, db, seeded):
    h = _onboard(client, level="A2")
    assert client.get("/api/v1/courses/general-a2", headers=h).json()["level_locked"] is False
    assert client.get("/api/v1/courses/general-a1", headers=h).json()["level_locked"] is False  # can always review lower levels


def test_every_level_ends_with_an_exam(db, seeded):
    for level in ("a1", "a2", "b1", "b2", "c1", "c2"):
        c = _course(db, f"general-{level}")
        mods = sorted(c.modules, key=lambda m: m.order_index)
        assert mods[-1].slug == "level-exam"
        assert db.scalar(select(Lesson).join(Module).where(Module.id == mods[-1].id)).pass_score == 70


def test_every_tense_has_its_own_unit(db, seeded):
    slugs = set(db.scalars(select(Module.slug)))
    tenses = ["present-simple", "present-continuous", "past-simple", "a2-past-continuous", "a2-will-future", "present-perfect",
              "b1-present-perfect-continuous", "b1-past-perfect", "b1-future-continuous", "b2-past-perfect-continuous",
              "b2-future-perfect", "b2-future-perfect-continuous"]
    assert len(tenses) == 12 and set(tenses) <= slugs


def test_seed_is_idempotent(db, seeded):
    from app.seed.units import seed_levels
    before = db.scalar(select(func.count()).select_from(Module))
    seed_levels(db)
    db.commit()
    assert db.scalar(select(func.count()).select_from(Module)) == before


def test_a1_new_grammar_units_and_themed_vocabulary(db, seeded):
    slugs = [m.slug for m in sorted(_course(db, "general-a1").modules, key=lambda m: m.order_index)]
    for s in ("a1-imperatives", "a1-object-pronouns", "a1-prepositions", "a1-question-words", "a1-like-want-would-like"):
        assert s in slugs
    assert slugs[-1] == "level-exam"
    from app.models import Vocabulary
    topics = {t for (t,) in db.execute(select(Vocabulary.topic).where(Vocabulary.cefr_level == "A1")).all() if t}
    assert {"family", "jobs", "home", "food_drink", "clothes", "weather", "transport"} <= topics
    assert db.scalar(select(func.count()).select_from(Vocabulary).where(Vocabulary.cefr_level == "A1")) >= 150
    assert not db.scalar(select(Vocabulary.id).where(Vocabulary.cefr_level == "A1", Vocabulary.pronunciation_ipa.is_(None),
                                                    Vocabulary.topic.is_not(None)).limit(1))


def test_a2_b1_new_grammar_units_and_themed_vocabulary(db, seeded):
    from app.models import Vocabulary
    want = {"general-a2": ("a2-present-perfect-for-since", "a2-as-as-too-enough", "a2-adverbs-manner",
                           "a2-indefinite-possessive-pronouns", "a2-defining-relative-clauses", "a2-first-conditional"),
            "general-b1": ("b1-so-such", "b1-question-tags", "b1-articles-pronouns-reflexive", "b1-indirect-questions",
                           "b1-past-ability-permission-obligation", "b1-state-activity-verbs")}
    for course, new in want.items():
        slugs = [m.slug for m in sorted(_course(db, course).modules, key=lambda m: m.order_index)]
        assert all(s in slugs for s in new) and slugs[-1] == "level-exam"
    for level in ("A2", "B1"):
        n = db.scalar(select(func.count()).select_from(Vocabulary).where(Vocabulary.cefr_level == level, Vocabulary.topic.is_not(None)))
        assert n >= 90
        assert not db.scalar(select(Vocabulary.id).where(Vocabulary.cefr_level == level, Vocabulary.topic.is_not(None),
                                                        Vocabulary.pronunciation_ipa.is_(None)).limit(1))


def test_b1_cambridge_vocabulary_modules_are_linked_to_words(db, seeded):
    from app.models import Vocabulary
    course = _course(db, "general-b1")
    slugs = [m.slug for m in sorted(course.modules, key=lambda m: m.order_index)]
    vocab = [s for s in slugs if s.startswith("vocab-")]
    assert len(vocab) == 13 and slugs[-1] == "level-exam" and slugs.index(vocab[0]) > slugs.index("b1-modals-deduction")
    for m in course.modules:
        if m.slug.startswith("vocab-"):
            assert [l.slug for l in sorted(m.lessons, key=lambda l: l.order_index)] == ["words", "practice", "check"]
            linked = db.scalar(select(func.count()).select_from(Vocabulary).where(Vocabulary.module_id == m.id))
            assert linked >= 12
    assert db.scalar(select(func.count()).select_from(Vocabulary).where(Vocabulary.cefr_level == "B1", Vocabulary.topic == "health")) >= 18


def test_b2_vocabulary_modules_from_the_word_list(db, seeded):
    from app.models import Vocabulary
    from app.seed.vocab_b2_more import MORE
    course = _course(db, "general-b2")
    slugs = [m.slug for m in sorted(course.modules, key=lambda m: m.order_index)]
    vocab = [s for s in slugs if s.startswith("vocab-")]
    assert len(vocab) == 23 and slugs[-1] == "level-exam"
    for m in course.modules:
        if m.slug.startswith("vocab-"):
            assert db.scalar(select(func.count()).select_from(Vocabulary).where(Vocabulary.module_id == m.id)) >= 12
    assert not db.scalar(select(Vocabulary.id).where(Vocabulary.cefr_level == "B2", Vocabulary.topic.is_not(None),
                                                    Vocabulary.topic.not_in(list(MORE)),  # newer themes: IPA still to be added by a teacher
                                                    Vocabulary.pronunciation_ipa.is_(None)).limit(1))


def test_a1_a2_vocabulary_modules_from_the_word_lists(db, seeded):
    from app.models import Vocabulary
    for slug, level in (("general-a1", "A1"), ("general-a2", "A2")):
        course = _course(db, slug)
        slugs = [m.slug for m in sorted(course.modules, key=lambda m: m.order_index)]
        assert len([s for s in slugs if s.startswith("vocab-")]) == 12 and slugs[-1] == "level-exam"
        for m in course.modules:
            if m.slug.startswith("vocab-"):
                assert db.scalar(select(func.count()).select_from(Vocabulary).where(Vocabulary.module_id == m.id)) >= 12
        assert not db.scalar(select(Vocabulary.id).where(Vocabulary.cefr_level == level, Vocabulary.topic.is_not(None),
                                                        Vocabulary.pronunciation_ipa.is_(None)).limit(1))


def test_b2_c1_new_units_and_c1_vocabulary_modules(db, seeded):
    from app.models import Vocabulary
    want = {"general-b2": ("b2-question-formation", "b2-comparatives-the-more", "b2-adjective-order-nouns", "b2-adverb-position", "b2-verbs-of-the-senses",
                           "b2-reporting-verbs", "b2-contrast-purpose", "b2-uncountable-quantifiers", "b2-articles-advanced"),
            "general-c1": ("c1-have-get", "c1-discourse-markers", "c1-pronouns-conjunctions", "c1-permission-obligation",
                           "c1-verb-object-patterns", "c1-compound-possessive-nouns")}
    for course, new in want.items():
        slugs = [m.slug for m in sorted(_course(db, course).modules, key=lambda m: m.order_index)]
        assert all(s in slugs for s in new) and slugs[-1] == "level-exam"
    c1 = [m for m in _course(db, "general-c1").modules if m.slug.startswith("vocab-")]
    assert len(c1) == 14
    assert db.scalar(select(func.count()).select_from(Vocabulary).where(Vocabulary.cefr_level == "C1", Vocabulary.module_id.is_not(None))) >= 200


def test_c2_vocabulary_modules(db, seeded):
    from app.models import Vocabulary
    slugs = [m.slug for m in sorted(_course(db, "general-c2").modules, key=lambda m: m.order_index)]
    assert slugs[-1] == "level-exam"
    assert len([s for s in slugs if s.startswith("vocab-")]) == 15
    assert db.scalar(select(func.count()).select_from(Vocabulary).where(Vocabulary.cefr_level == "C2", Vocabulary.module_id.is_not(None), Vocabulary.pronunciation_ipa.is_not(None))) >= 200
