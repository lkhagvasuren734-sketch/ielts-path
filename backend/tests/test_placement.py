from sqlalchemy import select

from app.models import Question, StudentSkillScore
from app.services.adaptive import estimate_cefr, focus_weights
from app.services.writing_rubric import score_writing
from tests.conftest import auth_headers, register

GOOD_PARA = ("I prefer to study in groups because I can learn from other people. For example, when I do not understand "
             "a grammar rule, my classmates often explain it in a simple way. However, studying alone also has advantages, "
             "since it is quieter and I can focus on my weaknesses. In conclusion, although both methods are useful, "
             "group study motivates me more and helps me practise speaking, which is my main goal.")


def _setup(client):
    h = auth_headers(register(client))
    client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": "B2", "target_band": "7.0",
                                                              "daily_study_minutes": 60, "main_objective": "ielts_academic"})
    return h


def _answers(db, data, grammar_ok=True, listening_ok=False):
    out = []
    for sec in data["assessment"]["sections"]:
        for q in sec["questions"]:
            dbq = db.get(Question, q["id"])
            ca = dbq.correct_answer or {}
            ok = grammar_ok if sec["section"] == "grammar" else listening_ok
            if q["question_type"] == "open_writing":
                out.append({"question_id": q["id"], "text": "Although it is cold, I love my city." if q["min_words"] < 20 else GOOD_PARA})
            elif "key" in ca:
                key = ca["key"] if ok else next(o["key"] for o in dbq.options if o["key"] != ca["key"])
                out.append({"question_id": q["id"], "key": key})
            else:
                out.append({"question_id": q["id"], "text": ca["accepted"][0] if ok else "wrong"})
    return out


def test_placement_flow_report_and_path(client, db, seeded):
    h = _setup(client)
    data = client.get("/api/v1/placement", headers=h).json()
    assert [s["section"] for s in data["assessment"]["sections"]] == ["grammar", "writing", "listening"]
    assert all("correct_answer" not in q for s in data["assessment"]["sections"] for q in s["questions"])
    att = client.post("/api/v1/placement/start", headers=h).json()
    assert client.post("/api/v1/placement/start", headers=h).json()["id"] == att["id"]  # resume, not duplicate
    r = client.post(f"/api/v1/placement/attempts/{att['id']}/submit", headers=h, json={"answers": _answers(db, data)})
    assert r.status_code == 200, r.text
    res = r.json()
    assert float(res["grammar_score"]) == 100 and float(res["listening_score"]) == 0
    assert res["weakest_skill"] == "listening"
    assert res["estimated_cefr"] in ("B1", "B2", "C1")
    assert "not an official IELTS score" in res["report"]["disclaimer_en"]
    w = res["report"]["focus_weights"]
    assert w["listening"] > w["grammar"] and min(w.values()) >= 0.1
    # profile updated, lessons open at the estimated level
    me = client.get("/api/v1/auth/me", headers=h).json()
    assert me["profile"]["placement_required"] is False and me["profile"]["current_level"] == res["estimated_cefr"]
    assert db.scalar(select(StudentSkillScore).where(StudentSkillScore.skill == "listening")).score == 0
    d = client.get("/api/v1/dashboard", headers=h).json()
    assert d["weakest_skill"] == "listening" and d["next_lesson"] is not None
    # cannot submit twice
    assert client.post(f"/api/v1/placement/attempts/{att['id']}/submit", headers=h, json={"answers": []}).status_code == 409


def test_other_user_cannot_submit(client, db, seeded):
    h1 = _setup(client)
    att = client.post("/api/v1/placement/start", headers=h1).json()
    h2 = auth_headers(register(client, email="other@example.com"))
    assert client.post(f"/api/v1/placement/attempts/{att['id']}/submit", headers=h2, json={"answers": []}).status_code == 404


def test_rubric_and_cefr():
    good, bad = score_writing(GOOD_PARA, 80), score_writing("i like group . it good", 80)
    assert good["score"] > 55 > bad["score"]
    assert estimate_cefr(10) == "A1" and estimate_cefr(60) == "B2" and estimate_cefr(95) == "C2"
    w = focus_weights({"grammar": 40, "writing": 35, "listening": 75})
    assert w["writing"] > w["listening"] and abs(sum(w.values()) - 1) < 0.01


def test_failing_the_b1_entry_test_sends_the_student_to_a2_or_a1(client, db, seeded):
    h = auth_headers(register(client))
    client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": "B1", "target_band": "6.0",
                                                              "daily_study_minutes": 30, "main_objective": "general_english"})
    b1 = client.get("/api/v1/courses/general-b1", headers=h).json()
    assert b1["modules"][0]["lessons"][0]["lock_reason"] == "placement_required"  # no B1 lessons before the test
    data = client.get("/api/v1/placement", headers=h).json()
    att = client.post("/api/v1/placement/start", headers=h).json()
    answers = [{"question_id": q["id"], "text": "no idea"} if q["question_type"] == "open_writing" else {"question_id": q["id"], "key": "zz", "text": "zz"}
               for s in data["assessment"]["sections"] for q in s["questions"]]
    res = client.post(f"/api/v1/placement/attempts/{att['id']}/submit", headers=h, json={"answers": answers}).json()
    entry = res["report"]["entry"]
    assert res["estimated_cefr"] in ("A1", "A2") and entry["passed"] is False and entry["target_level"] == "B1"
    assert set(entry["recommended_levels"]) == {"A1", "A2"} and entry["recommended_levels"][0] == res["estimated_cefr"]
    assert "A2 эсвэл A1 түвшинд суралцана уу" in res["report"]["recommendations"][0]["mn"]
    b1 = client.get("/api/v1/courses/general-b1", headers=h).json()
    assert b1["level_locked"] is True and b1["modules"][0]["lessons"][0]["lock_reason"] == "level_locked"
    assert client.get(f"/api/v1/courses/general-{res['estimated_cefr'].lower()}", headers=h).json()["level_locked"] is False
