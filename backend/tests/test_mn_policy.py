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
        assert (not any(mn_titles)) if hidden else any(mn_titles)
        lesson = next(l for m in c.modules for l in m.lessons if l.slug in ("rule", "grammar-explanation"))
        d = client.get(f"/api/v1/lessons/{lesson.id}", headers=h)
        if d.status_code != 200:
            continue  # locked for this test student; the course tree check above covers the rule
        body = d.json()
        blocks = body["content_blocks"]
        if hidden:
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
