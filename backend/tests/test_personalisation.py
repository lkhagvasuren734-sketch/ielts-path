from sqlalchemy import select

from app.models import StudentSkillScore, User
from app.services import personalisation
from tests.conftest import auth_headers, register


def _student(client, db, email, scores, minutes=90):
    h = auth_headers(register(client, email=email))
    client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": "B1", "target_band": "6.5",
                                                              "daily_study_minutes": minutes, "main_objective": "ielts_academic"})
    u = db.scalar(select(User).where(User.email == email))
    for skill, v in scores.items():
        db.add(StudentSkillScore(user_id=u.id, skill=skill, score=v, source="placement"))
    db.commit()
    return h


EXAMPLE = {"grammar": 75, "vocabulary": 68, "reading": 72, "listening": 45, "writing": 42, "speaking": 55}
OPPOSITE = {"grammar": 40, "vocabulary": 45, "reading": 50, "listening": 80, "writing": 85, "speaking": 80}


def _minutes(plan):
    out = {}
    for i in plan["items"]:
        out[i["skill"]] = out.get(i["skill"], 0) + i["minutes"]
    return out


def test_priorities_are_the_weakest_skills():
    assert personalisation.priorities(EXAMPLE) == ["writing", "listening", "speaking"]
    assert personalisation.priorities({s: 90 for s in personalisation.SKILLS}) == []
    # a skill that was never measured is a candidate, but behind measured weak skills
    assert personalisation.priorities({**EXAMPLE, "reading": None}) == ["writing", "listening", "speaking"]


def test_profile_endpoint_ranks_skills(client, db, seeded):
    h = _student(client, db, "a@example.com", EXAMPLE)
    r = client.get("/api/v1/plan/profile", headers=h).json()
    assert r["priorities"] == ["writing", "listening", "speaking"]
    assert [s["skill"] for s in r["skills"][:3]] == ["writing", "listening", "speaking"]
    by = {s["skill"]: s for s in r["skills"]}
    assert by["writing"]["priority"] == 1 and by["grammar"]["priority"] is None
    assert by["writing"]["status"] == "priority" and by["grammar"]["status"] == "strong"
    assert by["writing"]["share"] > by["grammar"]["share"] and by["writing"]["minutes"] > by["grammar"]["minutes"]


def test_weak_skills_get_more_activities_and_minutes(client, db, seeded):
    ha = _student(client, db, "a@example.com", EXAMPLE)
    hb = _student(client, db, "b@example.com", OPPOSITE)
    a = client.get("/api/v1/plan/today", headers=ha).json()
    b = client.get("/api/v1/plan/today", headers=hb).json()
    assert a["focus_skills"] == ["writing", "listening", "speaking"]
    assert b["focus_skills"][0] == "grammar"
    ma, mb = _minutes(a), _minutes(b)
    assert ma["writing"] > mb["writing"] and ma["listening"] > mb["listening"]
    assert mb["grammar"] > ma["grammar"]
    # more separate activities for the weakest skill, and every item says why it is there
    count = lambda p, s: sum(1 for i in p["items"] if i["skill"] == s)
    assert count(a, "writing") >= 2 and count(a, "writing") > count(a, "grammar")
    assert all(i["reason_en"] and i["reason_mn"] for i in a["items"])
    assert any("42%" in i["reason_en"] for i in a["items"])
    assert sum(i["minutes"] for i in a["items"]) == 90
    # the two students do not get the same day
    assert [i["key"] for i in a["items"]] != [i["key"] for i in b["items"]] or ma != mb


def test_short_plan_keeps_the_top_priority(client, db, seeded):
    h = _student(client, db, "c@example.com", EXAMPLE, minutes=20)
    plan = client.get("/api/v1/plan/today", headers=h).json()
    assert len(plan["items"]) == 2 and sum(i["minutes"] for i in plan["items"]) == 20
