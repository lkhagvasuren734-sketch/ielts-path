"""Practice IELTS sets: timed parts per skill (3 reading passages, 4 listening sections), hidden answer keys, grading and bands, review of each answer, history."""
from datetime import timedelta

from app.seed.ielts_sets import TESTS
from sqlalchemy import select

from app.models import User
from app.models.enums import CEFRLevel
from app.services.access import utcnow
from tests.conftest import auth_headers, register as _register

BASE = "/api/v1/ielts-tests"


def register(client, email="student@example.com", **kw):
    """A student who already passed the B1 exam (level B2), so IELTS is open."""
    tokens = _register(client, email=email, **kw)
    from app.db.session import SessionLocal
    with SessionLocal() as db:
        u = db.scalar(select(User).where(User.email == email))
        from app.models import UserProfile
        if u.profile is None:
            db.add(UserProfile(user_id=u.id, current_level=CEFRLevel.B2))
        else:
            u.profile.current_level = CEFRLevel.B2
        db.commit()
    return tokens


def _test(slug):
    return next(t for t in TESTS if t["slug"] == slug)


def _keys(slug):
    out, used = {}, {}
    for p in _test(slug)["content"]["parts"]:
        for q in p["questions"]:
            a = q["answer"]
            if "keys" in a:  # "choose two": the nth question of the group takes the nth correct letter
                i = used.get(q["group"], 0)
                used[q["group"]] = i + 1
                out[str(q["n"])] = a["keys"][i]
            else:
                out[str(q["n"])] = a["key"] if "key" in a else a["accepted"][0]
    return out


def test_twelve_sets_four_skills_two_timed_parts_each():
    assert len(TESTS) == 180
    split = [t for t in TESTS if "-part-" in t["slug"]]
    assert len(split) == 132 and all(len(t["content"]["parts"]) == 1 for t in split)
    for t in [t for t in TESTS if "-part-" not in t["slug"]]:
        parts = t["content"]["parts"]
        want = {"listening": 4, "reading": 3, "writing": 2, "speaking": 2}[t["skill"]]
        assert len(parts) == want and all(p["minutes"] > 0 for p in parts) and t["minutes"] == sum(p["minutes"] for p in parts)
    for n in range(1, 13):
        by = {t["skill"]: t for t in TESTS if t["content"]["set"] == n and "-part-" not in t["slug"]}
        assert set(by) == {"listening", "reading", "writing", "speaking"}
        assert [p["minutes"] for p in by["reading"]["content"]["parts"]] == [20, 20, 20]
        assert [p["minutes"] for p in by["writing"]["content"]["parts"]] == [20, 40]
        assert [len(p["questions"]) for p in by["listening"]["content"]["parts"]] == [10, 10, 10, 10]
        assert [len(p["questions"]) for p in by["reading"]["content"]["parts"]] == [13, 13, 14]
        assert by["listening"]["minutes"] == 30 and by["reading"]["minutes"] == 60


def test_list_and_hidden_answer_key(client, seeded):
    h = auth_headers(register(client))
    tests = client.get(BASE, headers=h).json()
    assert len(tests) == 180 and {t["skill"] for t in tests} == {"listening", "reading", "writing", "speaking"}
    assert next(t for t in tests if t["slug"] == "set-01-reading")["part_minutes"] == [20, 20, 20]
    body = client.get(f"{BASE}/set-01-listening", headers=h).json()
    assert body["question_count"] == 40 and "transcript" not in str(body) and [p["minutes"] for p in body["parts"]] == [8, 8, 7, 7]
    q = body["parts"][0]["questions"][0]
    assert "answer" not in q and "explanation" not in q
    assert client.get(f"{BASE}/set-01-listening/audio/0", headers=h).json()["lines"]
    assert client.get(f"{BASE}/set-01-reading/audio/0", headers=h).status_code == 404
    assert client.get(BASE).status_code == 401


def test_listening_all_correct_then_mixed_with_review(client, seeded):
    h = auth_headers(register(client))
    r = client.post(f"{BASE}/set-03-listening/submit", headers=h, json={"answers": _keys("set-03-listening"), "seconds_used": 700}).json()
    assert r["result"]["raw"] == 40 and r["band"] == 9.0
    mixed = _keys("set-03-listening")
    mixed["1"] = "Smith"
    mixed["12"] = "Z"  # not a valid option for any question type
    mixed["40"] = ""
    r2 = client.post(f"{BASE}/set-03-listening/submit", headers=h, json={"answers": mixed}).json()
    res = r2["result"]
    assert res["raw"] == 37 and res["total"] == 40 and r2["band"] < 9
    wrong = [q for q in res["questions"] if not q["is_correct"]]
    assert {q["n"] for q in wrong} == {1, 12, 40}
    assert all(q["correct_answer"] and q["explanation"] for q in wrong)
    assert next(q for q in wrong if q["n"] == 40)["your_answer"] is None
    assert sum(p["correct"] for p in res["parts"]) == 37 and sum(t["total"] for t in res["types"]) == 40
    assert len(client.get(f"{BASE}/history", headers=h).json()) == 2
    one = client.get(f"{BASE}/attempts/{r2['id']}", headers=h).json()
    assert one["result"]["raw"] == 37
    other = auth_headers(register(client, email="other@example.com"))
    assert client.get(f"{BASE}/attempts/{r2['id']}", headers=other).status_code == 404
    best = next(t for t in client.get(BASE, headers=h).json() if t["slug"] == "set-03-listening")
    assert best["attempts"] == 2 and best["best_band"] == 9.0


def test_every_reading_and_listening_set_scores_full_marks_with_its_own_key(client, seeded):
    h = auth_headers(register(client))
    for n in range(1, 13):
        for sk in ("listening", "reading"):
            slug = f"set-{n:02d}-{sk}"
            r = client.post(f"{BASE}/{slug}/submit", headers=h, json={"answers": _keys(slug)}).json()
            assert r["result"]["raw"] == r["result"]["total"] == 40, slug


def test_reading_types_and_empty_submit(client, seeded):
    h = auth_headers(register(client))
    assert client.post(f"{BASE}/set-02-reading/submit", headers=h, json={"answers": {}}).status_code == 422
    r = client.post(f"{BASE}/set-02-reading/submit", headers=h, json={"answers": _keys("set-02-reading")}).json()
    assert r["result"]["raw"] == 40 and {"tfng", "mcq", "gap_fill"} <= {t["type"] for t in r["result"]["types"]}


def test_writing_and_speaking_estimates(client, seeded):
    h = auth_headers(register(client))
    essay = ("University education should be available to everyone, but I believe students should contribute to the cost. "
             "On the one hand, free education would give every student an equal opportunity. However, governments have limited budgets, "
             "so universities may lose quality if they depend on taxes alone. Moreover, students who pay fees usually value their courses more. ") * 3
    r = client.post(f"{BASE}/set-01-writing/submit", headers=h, json={"answers": {"1": essay}}).json()
    t = r["result"]["tasks"][1]
    assert r["result"]["estimate"] is True and 0 < r["band"] <= 9 and t["words"] > 100 and r["result"]["tasks"][0]["band"] == 0
    junk = client.post(f"{BASE}/set-01-writing/submit", headers=h, json={"answers": {"1": "I like cats. I like cats."}}).json()
    assert junk["band"] < r["band"] and junk["band"] <= 4.0
    sp = client.post(f"{BASE}/set-01-speaking/submit", headers=h, json={"answers": {"0-0": "My hometown is a quiet city near the mountains, and I like it because the air is clean and the people are friendly."}}).json()
    assert sp["result"]["skill"] == "speaking" and sp["result"]["tasks"][0]["bands"]


def test_each_part_is_its_own_test(client, seeded):
    h = auth_headers(register(client))
    body = client.get(f"{BASE}/set-01-writing-part-2", headers=h).json()
    assert len(body["parts"]) == 1 and body["minutes"] == 40
    r = client.post(f"{BASE}/set-01-reading-part-3/submit", headers=h, json={"answers": _keys("set-01-reading-part-3")}).json()
    assert r["result"]["raw"] == r["result"]["total"] == 14
    assert client.get(f"{BASE}/set-01-listening-part-4/audio/0", headers=h).json()["lines"]


def test_one_free_section_for_everyone_and_the_rest_needs_payment(client, seeded, db):
    h = auth_headers(_register(client, email="low@example.com"))  # no level yet
    u = db.scalar(select(User).where(User.email == "low@example.com"))
    u.trial_ends_at = utcnow() - timedelta(days=1)
    db.commit()
    tests = {t["slug"]: t for t in client.get(BASE, headers=h).json()}
    assert [s for s, t in tests.items() if t["locked"] is None] == ["set-01-listening-part-1"] == [s for s, t in tests.items() if t["free"]]
    assert client.get(f"{BASE}/set-01-listening-part-1", headers=h).status_code == 200
    assert client.get(f"{BASE}/set-01-listening-part-1/audio/0", headers=h).json()["lines"]
    r = client.post(f"{BASE}/set-01-listening-part-1/submit", headers=h, json={"answers": _keys("set-01-listening-part-1")})
    assert r.status_code == 200 and r.json()["result"]["raw"] == 10
    for path in ("set-01-reading", "set-01-listening-part-2", "set-01-listening/audio/0", "set-01-listening/audio/0/file"):
        assert client.get(f"{BASE}/{path}", headers=h).status_code == 402, path
    assert client.post(f"{BASE}/set-01-reading/submit", headers=h, json={"answers": {"1": "x"}}).status_code == 402
