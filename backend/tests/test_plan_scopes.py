"""Per-level plans: each plan opens only its own levels for 30 days; the B1+ bundle opens B1, B2, C1, C2 and IELTS at once."""
from datetime import timedelta

from sqlalchemy import select

from app.models import Subscription, SubscriptionPlan, User
from app.models.enums import SubscriptionStatus
from app.services.access import get_access_state, utcnow
from tests.conftest import auth_headers, register


def _grant(db, user, code):
    plan = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == code))
    now = utcnow()
    db.add(Subscription(user_id=user.id, plan_id=plan.id, status=SubscriptionStatus.active, starts_at=now - timedelta(minutes=1),
                        expires_at=now + timedelta(days=30), price_paid_mnt=plan.price_mnt))
    user.trial_ends_at = now - timedelta(days=1)
    db.commit()


def test_public_plans_and_prices(client, seeded):
    plans = {p["code"]: p for p in client.get("/api/v1/billing/plans").json()}
    assert {c: p["price_mnt"] for c, p in plans.items()} == {"a1a2": 19000, "b1": 29900, "b2": 29900, "c1": 39900, "c2": 39900,
                                                              "ielts": 49900, "b2plus": 69900, "a1a2_6m": 91200, "b2c2_6m": 191520}
    assert plans["b2plus"]["scopes"] == ["B1", "B2", "C1", "C2", "IELTS"]
    assert all(p["info_en"] and p["info_mn"] for p in plans.values())  # the payment page says what each plan includes


def test_each_plan_opens_only_its_levels(client, seeded, db):
    register(client)
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    _grant(db, user, "b1")
    a = get_access_state(db, user)
    assert a.covers("B1") and not a.covers("B2") and not a.covers("IELTS")
    _grant(db, user, "b2plus")
    a = get_access_state(db, user)
    assert all(a.covers(x) for x in ("B1", "B2", "C1", "C2", "IELTS")) and not a.covers("A1")


def test_b1plus_bundle_opens_every_level_without_exams(client, seeded, db):
    def first_lessons(h):
        out = {}
        for lv in ("b1", "b2", "c1", "c2"):
            course = client.get(f"/api/v1/courses/general-{lv}", headers=h).json()
            lesson = next(x for m in course["modules"] for x in m["lessons"] if x["is_premium"])
            out[lv] = (course["level_locked"], client.get(f"/api/v1/lessons/{lesson['id']}", headers=h).status_code)
        return out

    for i, level in enumerate(("A1", "B1")):  # B1 here still has the placement test to do
        email = f"bundle{i}@example.com"
        h = auth_headers(register(client, email=email))
        client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": level, "target_band": "6.0",
                                                                  "daily_study_minutes": 30, "main_objective": "general_english"})
        user = db.scalar(select(User).where(User.email == email))
        _grant(db, user, "c1")  # a single-level plan still waits for the exam
        assert first_lessons(h)["c1"] == (True, 409)
        _grant(db, user, "b2plus")
        assert first_lessons(h) == {lv: (False, 200) for lv in ("b1", "b2", "c1", "c2")}
        listed = {c["slug"]: c for c in client.get("/api/v1/courses", headers=h).json()}
        assert not any(listed[f"general-{lv}"]["level_locked"] for lv in ("b1", "b2", "c1", "c2"))
        assert listed["general-a1"]["subscription_locked"] is True  # lower levels are not in the bundle


def test_b1plus_bundle_opens_lessons_in_any_order_but_suggests_them_in_order(client, seeded, db):
    h = auth_headers(register(client))
    client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": "B1", "target_band": "6.0",
                                                              "daily_study_minutes": 30, "main_objective": "general_english"})
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    user.profile.placement_required = False
    user.profile.current_level = "B1"
    _grant(db, user, "b1")

    def lessons(slug):
        course = client.get(f"/api/v1/courses/{slug}", headers=h).json()
        return [x for m in course["modules"] for x in m["lessons"]]

    b1 = lessons("general-b1")
    late = next(x for x in b1[2:] if x["slug"] != "level-exam")
    assert late["lock_reason"] == "complete_previous"  # a single-level plan keeps the lesson order
    assert client.get(f"/api/v1/lessons/{late['id']}", headers=h).status_code == 409
    _grant(db, user, "b2plus")
    assert client.get(f"/api/v1/lessons/{late['id']}", headers=h).status_code == 200
    for slug in ("general-b1", "general-b2", "general-c1", "general-c2", "ielts-academic"):
        assert not any(x["locked"] for x in lessons(slug)), slug
    db.expire_all()
    from app.services.learning_engine import recommend
    general = [r for r in recommend(db, user, limit=50) if r["course_slug"] == "general-b1" and r["slug"] != "level-exam"]
    assert [str(r["id"]) for r in general] == [b1[0]["id"]]  # the daily plan still goes through the course step by step


def test_seed_renames_the_old_b1_c2_plan_without_crashing(client, seeded, db):
    """Production had the plan under its first name (b1c2_6m); the next deploy must rename it, not insert a duplicate."""
    from app.seed import run as seed_run
    p = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == "b2c2_6m"))
    p.code, p.name_en = "b1c2_6m", "B1-C2 · 6 months"
    db.commit()
    seed_run.seed_plans_and_settings(db)
    db.commit()
    codes = [x.code for x in db.scalars(select(SubscriptionPlan))]
    assert "b2c2_6m" in codes and "b1c2_6m" not in codes and codes.count("b2c2_6m") == 1


def test_seed_syncs_plan_prices_to_the_price_list(db):
    """A price change in PLAN_ROWS must reach a database that already has the plans."""
    from sqlalchemy import select

    from app.models import SubscriptionPlan
    from app.seed.run import PLAN_ROWS, seed_plans_and_settings

    seed_plans_and_settings(db)
    db.commit()
    p = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == "b2plus"))
    p.price_mnt = 70000
    db.commit()
    seed_plans_and_settings(db)
    db.commit()
    db.refresh(p)
    assert p.price_mnt == dict((c, pr) for c, _, _, pr in PLAN_ROWS)["b2plus"] == 69900


def test_ielts_plan_opens_practice_and_tests_without_the_b1_exam(client, seeded, db):
    for i, (code, status) in enumerate({"b1": 402, "ielts": 200, "b2plus": 200}.items()):
        email = f"s{i}@example.com"
        h = auth_headers(register(client, email=email))
        # Says B1 but has not taken the placement test: that must not hold back something they paid for.
        client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": "B1", "target_band": "6.0",
                                                                  "daily_study_minutes": 30, "main_objective": "ielts_academic"})
        _grant(db, db.scalar(select(User).where(User.email == email)), code)
        course = client.get("/api/v1/courses/ielts-academic", headers=h).json()
        assert course["level_locked"] is False and course["subscription_locked"] is (status == 402)
        for m in course["modules"]:
            assert client.get(f"/api/v1/lessons/{m['lessons'][0]['id']}", headers=h).status_code == status, (code, m["slug"])
        assert client.get("/api/v1/ielts-tests/set-02-reading", headers=h).status_code == status


def test_first_ielts_practice_lesson_of_each_skill_is_free(client, seeded, db):
    from app.seed.run import apply_free_model
    apply_free_model(db)
    h = auth_headers(register(client))
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    user.trial_ends_at = utcnow() - timedelta(days=1)
    db.commit()
    course = client.get("/api/v1/courses/ielts-academic", headers=h).json()
    free = [(m["slug"], x) for m in course["modules"] for x in m["lessons"] if not x["locked"]]
    assert [(slug, x["slug"]) for slug, x in free] == [("ielts-listening", "section-1-form-completion"), ("ielts-reading", "tfng"),
                                                       ("ielts-writing", "task-1-line-graph"), ("ielts-speaking", "part-1")]
    assert all(client.get(f"/api/v1/lessons/{x['id']}", headers=h).status_code == 200 for _, x in free)
