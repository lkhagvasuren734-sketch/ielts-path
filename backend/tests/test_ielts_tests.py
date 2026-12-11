"""Practice IELTS tests: answer keys stay hidden, grading and bands, review of each answer, history."""
from app.seed.ielts_tests_data import TESTS
from tests.conftest import auth_headers, register

BASE = "/api/v1/ielts-tests"


def _keys(slug):
    t = next(t for t in TESTS if t["slug"] == slug)
    out = {}
    for p in t["content"]["parts"]:
        for q in p["questions"]:
            a = q["answer"]
            out[str(q["n"])] = a["key"] if "key" in a else a["accepted"][0]
    return out


def test_list_and_hidden_answer_key(client, seeded):
    h = auth_headers(register(client))
    tests = client.get(BASE, headers=h).json()
    assert {t["skill"] for t in tests} == {"listening", "reading", "writing", "speaking"}
    body = client.get(f"{BASE}/listening-practice-1", headers=h).json()
    assert body["question_count"] == 10 and "transcript" not in str(body)
    q = body["parts"][0]["questions"][0]
    assert "answer" not in q and "explanation" not in q
    assert client.get(f"{BASE}/listening-practice-1/audio/0", headers=h).json()["lines"]
    assert client.get(f"{BASE}/reading-practice-1/audio/0", headers=h).status_code == 404
    assert client.get(BASE).status_code == 401


def test_listening_all_correct_then_mixed_with_review(client, seeded):
    h = auth_headers(register(client))
    r = client.post(f"{BASE}/listening-practice-1/submit", headers=h, json={"answers": _keys("listening-practice-1"), "seconds_used": 700}).json()
    assert r["result"]["raw"] == 10 and r["band"] == 9.0
    mixed = _keys("listening-practice-1")
    mixed["1"] = "Smith"
    mixed["6"] = "C"
    mixed["10"] = ""
    r2 = client.post(f"{BASE}/listening-practice-1/submit", headers=h, json={"answers": mixed}).json()
    res = r2["result"]
    assert res["raw"] == 7 and res["total"] == 10 and r2["band"] < 9
    wrong = [q for q in res["questions"] if not q["is_correct"]]
    assert {q["n"] for q in wrong} == {1, 6, 10}
    assert all(q["correct_answer"] and q["explanation"] for q in wrong)
    assert next(q for q in wrong if q["n"] == 10)["your_answer"] is None
    assert sum(p["correct"] for p in res["parts"]) == 7 and sum(t["total"] for t in res["types"]) == 10
    hist = client.get(f"{BASE}/history", headers=h).json()
    assert len(hist) == 2
    one = client.get(f"{BASE}/attempts/{r2['id']}", headers=h).json()
    assert one["result"]["raw"] == 7
    other = auth_headers(register(client, email="other@example.com"))
    assert client.get(f"{BASE}/attempts/{r2['id']}", headers=other).status_code == 404
    best = next(t for t in client.get(BASE, headers=h).json() if t["slug"] == "listening-practice-1")
    assert best["attempts"] == 2 and best["best_band"] == 9.0


def test_reading_types_and_empty_submit(client, seeded):
    h = auth_headers(register(client))
    assert client.post(f"{BASE}/reading-practice-1/submit", headers=h, json={"answers": {}}).status_code == 422
    r = client.post(f"{BASE}/reading-practice-1/submit", headers=h, json={"answers": _keys("reading-practice-1")}).json()
    assert r["result"]["raw"] == 10
    labels = {t["type"] for t in r["result"]["types"]}
    assert {"tfng", "mcq", "gap_fill"} <= labels


def test_writing_and_speaking_estimates(client, seeded):
    h = auth_headers(register(client))
    essay = ("University education should be available to everyone, but I believe students should contribute to the cost. "
             "On the one hand, free education would give every student an equal opportunity. However, governments have limited budgets, "
             "so universities may lose quality if they depend on taxes alone. Moreover, students who pay fees usually value their courses more. ") * 3
    r = client.post(f"{BASE}/writing-task2-practice-3/submit", headers=h, json={"answers": {"0": essay}}).json()
    t = r["result"]["tasks"][0]
    assert r["result"]["estimate"] is True and 0 < r["band"] <= 9 and t["words"] > 100 and t["tips"] is not None
    junk = client.post(f"{BASE}/writing-task2-practice-3/submit", headers=h, json={"answers": {"0": "I like cats. I like cats."}}).json()
    assert junk["band"] < r["band"] and junk["band"] <= 4.0
    sp = client.post(f"{BASE}/speaking-practice-1/submit", headers=h, json={"answers": {"0-0": "My hometown is a quiet city near the mountains, and I like it because the air is clean and the people are friendly."}}).json()
    assert sp["result"]["skill"] == "speaking" and sp["result"]["tasks"][0]["bands"]
