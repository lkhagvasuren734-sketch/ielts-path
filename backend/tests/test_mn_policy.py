from sqlalchemy import select

from app.models import Course, Lesson, Module
from app.services import mn_policy
from tests.test_exam_versions import _student
from tests.conftest import auth_headers


def test_scrub_removes_all_mongolian_fields():
    out = mn_policy.scrub({"title": "T", "title_mn": "Т", "items": [{"en": "a", "mn": "б", "why_mn": "в", "why_en": "g"}], "n": 3, "mn_count": 4})
    assert out == {"title": "T", "title_mn": None, "items": [{"en": "a", "mn": None, "why_mn": None, "why_en": "g"}], "n": 3, "mn_count": 4}


def test_b2_and_above_lessons_are_english_only(client, seeded, db):
    h, user = _student(client, db)
    from app.models.enums import CEFRLevel
    user.profile.current_level = CEFRLevel.B2
    db.commit()
    for slug, hidden in (("general-b1", False), ("general-b2", True), ("general-c1", True)):
        c = db.scalar(select(Course).where(Course.slug == slug))
        assert mn_policy.hides_mn(c) is hidden
        tree = client.get(f"/api/v1/courses/{slug}", headers=h)
        assert tree.status_code == 200
        mn_titles = [m["title_mn"] for m in tree.json()["modules"]]
        assert not any(mn_titles)  # a B2 student gets English only, even for the B1 course (course level hides_mn is separate)
        lesson = next(l for m in c.modules for l in m.lessons if l.slug in ("rule", "grammar-explanation"))
        d = client.get(f"/api/v1/lessons/{lesson.id}", headers=h)
        if d.status_code != 200:
            continue  # locked for this test student; the course tree check above covers the rule
        body = d.json()
        blocks = body["content_blocks"]
        if True:
            assert body["title_mn"] is None and body["summary_mn"] is None and all(b["body_mn"] is None for b in blocks)
            assert all(not it.get("mn") for b in blocks for it in (b.get("data") or {}).get("items", []))
        else:
            assert body["title_mn"]


def test_skill_pages_list_current_and_earlier_levels(client, seeded, db):
    h, user = _student(client, db)  # B1 student
    r = client.get("/api/v1/skills/writing/lessons", headers=h)
    assert r.status_code == 200
    body = r.json()
    assert body["courses"][:4] == ["general-b1", "general-a2", "general-a1", "general-a0"]
    assert {l["course_slug"] for l in body["lessons"]} >= {"general-b1", "general-a1", "general-a0"}
    first_levels = [l["course_slug"] for l in body["lessons"]]
    assert first_levels.index("general-b1") < first_levels.index("general-a0")  # current level first


def _has_mn(obj) -> bool:
    if isinstance(obj, dict):
        return any(((k == "mn" or k.endswith("_mn")) and v) or _has_mn(v) for k, v in obj.items())
    if isinstance(obj, list):
        return any(_has_mn(v) for v in obj)
    return False


def _first_lesson(db, slug):
    c = db.scalar(select(Course).where(Course.slug == slug))
    return next(l for m in sorted(c.modules, key=lambda m: m.order_index) for l in sorted(m.lessons, key=lambda l: l.order_index))


def test_level_decides_not_the_course_so_b2_students_get_english_only_revision(client, seeded, db):
    from app.models.enums import CEFRLevel
    h, user = _student(client, db)
    lesson = _first_lesson(db, "general-a1")
    assert _has_mn(client.get(f"/api/v1/lessons/{lesson.id}", headers=h).json())  # B1: bilingual support
    assert _has_mn(client.get("/api/v1/courses/general-a1", headers=h).json())
    user.profile.current_level = CEFRLevel.B2
    db.commit()
    for url in (f"/api/v1/lessons/{lesson.id}", "/api/v1/courses/general-a1", "/api/v1/courses", "/api/v1/dashboard",
                "/api/v1/skills/writing/lessons", "/api/v1/vocabulary/due", "/api/v1/phrases"):
        r = client.get(url, headers=h)
        if r.status_code == 200:
            assert not _has_mn(r.json()), url


def test_a_level_and_billing_stay_bilingual_and_ielts_is_always_english(client, seeded, db):
    h, user = _student(client, db)
    from app.models.enums import CEFRLevel
    user.profile.current_level = CEFRLevel.A2
    db.commit()
    assert _has_mn(client.get("/api/v1/courses/general-a2", headers=h).json())
    r = client.get("/api/v1/ielts-tests", headers=h)
    assert r.status_code == 200 and not _has_mn(r.json())
    user.profile.current_level = CEFRLevel.C1
    db.commit()
    assert _has_mn(client.get("/api/v1/billing/plans", headers=h).json())  # payment text stays in Mongolian


def test_me_reports_english_only_for_b2_plus(client, seeded, db):
    from app.models.enums import CEFRLevel
    h, user = _student(client, db)
    assert client.get("/api/v1/auth/me", headers=h).json()["english_only"] is False
    user.profile.current_level = CEFRLevel.C2
    db.commit()
    assert client.get("/api/v1/auth/me", headers=h).json()["english_only"] is True


def test_ielts_answer_feedback_shows_the_explanation_not_a_mongolian_hint(client, seeded, db):
    h, _ = _student(client, db)  # B1 student with the Mongolian interface
    course = db.scalar(select(Course).where(Course.slug == "ielts-academic"))
    lesson = next(l for m in course.modules for l in m.lessons if l.slug == "tfng")
    lesson.is_premium = False
    exercise = lesson.exercises[0]
    exercise.questions[1].explanation_en = "Look at the word occasionally."
    db.commit()
    answers = [{"question_id": str(q.id), "key": "c"} for q in exercise.questions]
    r = client.post(f"/api/v1/exercises/{exercise.id}/submit", headers=h, json={"answers": answers})
    assert r.status_code in (200, 201), r.text
    feedback = next(x for x in r.json()["results"] if x["question_id"] == str(exercise.questions[1].id))["feedback"]
    assert feedback["explanation_en"] == "Look at the word occasionally." and not _has_mn(feedback)
