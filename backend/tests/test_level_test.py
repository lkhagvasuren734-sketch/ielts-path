from app.seed import level_test_data as D
from app.services import level_test
from tests.test_exam_versions import _student


def _answers(variant, reading_right, listening_right, writing="", speaking=()):
    """reading_right / listening_right: set of level indexes (0 = A1 ... 5 = C2) answered correctly; the others get a wrong option."""
    def pick(items, right, prefix):
        out = {}
        for i, (_lv, _t, qs) in enumerate(items):
            for j, q in enumerate(qs):
                good = q["options"].index(q["answer"])
                out[f"{prefix}{i}q{j}"] = "abcdef"[good if i in right else (good + 1) % len(q["options"])]
        return out
    return {"reading": pick(D.READING[variant], reading_right, "r"), "listening": pick(D.LISTENING[variant], listening_right, "l"),
            "writing": writing, "speaking": list(speaking)}


def test_every_level_has_two_questions_and_correct_answers_are_options():
    for v in range(len(D.READING)):
        for items in (D.READING[v], D.LISTENING[v]):
            assert [lv for lv, _t, _q in items] == D.LEVELS
            for _lv, _t, qs in items:
                assert len(qs) >= 2
                assert all(q["answer"] in q["options"] and q["why"] for q in qs)
    assert 3 <= len(D.WRITING) == len(D.SPEAKING) == len(D.SPEAKING_MN) == len(D.READING) == len(D.LISTENING)


def test_level_is_the_last_level_of_an_unbroken_run():
    rows = lambda ok: [{"correct": 2 if i in ok else 0, "questions": [1, 2]} for i in range(6)]
    assert level_test._level_from_passes(rows({0, 1, 2}))[0] == 3  # A1-B1 right
    assert level_test._level_from_passes(rows({0, 1, 2, 5}))[0] == 3  # a lucky C2 does not count
    assert level_test._level_from_passes(rows(set()))[0] == 0
    assert level_test._level_from_passes(rows(set(range(6))))[0] == 6
    half = rows({0, 1})
    half[2]["correct"] = 1
    assert level_test._level_from_passes(half) == (2, True)  # close to the next level


def test_flow_daily_limit_and_feedback_language(client, seeded, db):
    h, user = _student(client, db)
    assert client.get("/api/v1/level-test", headers=h).json()["available"] is True
    s = client.post("/api/v1/level-test/start", headers=h).json()
    content = s["content"]
    assert "answer" not in str(content["reading"]) and len(content["reading"]) == 6 and len(content["listening"]) == 6
    v = db.get(level_test.LevelTestAttempt, __import__("uuid").UUID(s["id"])).variant
    text = ("I like visiting the lake near my town because it is quiet and beautiful. When I go there, I usually walk along the water, "
            "and I take photos of the birds. However, I also enjoy swimming in summer, which is my favourite activity. For example, last year my friends and I "
            "stayed for a whole weekend. I like it because it helps me relax after a busy week.")
    speak = ["My name is Ana and I live in a small town near the mountains. I work as a teacher, and I like my job because I enjoy working with children.",
             "In the morning I get up early, have breakfast and go to school. In the evening I usually cook dinner and read, because it helps me relax.",
             "Last summer I travelled to the coast with my family. We stayed in a small hotel, and although it rained on the first day, we had a lovely time."]
    r = client.post(f"/api/v1/level-test/attempts/{s['id']}/submit", headers=h, json=_answers(v, {0, 1, 2}, {0, 1, 2, 5}, text, speak))
    assert r.status_code == 200, r.text
    res = r.json()
    assert res["skills"]["reading"]["level"] == "B1" and res["skills"]["listening"]["level"] == "B1"
    assert res["skills"]["writing"]["index"] >= 2 and res["skills"]["speaking"]["index"] >= 2
    print({k: v["level"] for k, v in res["skills"].items()}, res["skills"]["writing"]["criteria"], res["skills"]["speaking"]["details"])
    assert res["english_only"] is False and all("mn" in p for p in res["feedback"]["reading"])
    assert "100%" in res["disclaimer_mn"] or "100" in res["disclaimer_mn"]
    assert any("B2" in p["en"] for p in res["feedback"]["reading"])
    # once per day
    assert client.get("/api/v1/level-test", headers=h).json()["available"] is False
    again = client.post("/api/v1/level-test/start", headers=h)
    assert again.status_code == 409 and again.json()["error"]["code"] == "daily_limit"
    assert client.get(f"/api/v1/level-test/results/{s['id']}", headers=h).json()["overall"] == res["overall"]
    assert client.post(f"/api/v1/level-test/attempts/{s['id']}/submit", headers=h, json={}).status_code == 409


def test_b2_and_above_gets_english_only_feedback(client, seeded, db):
    h, _ = _student(client, db)
    s = client.post("/api/v1/level-test/start", headers=h).json()
    v = db.get(level_test.LevelTestAttempt, __import__("uuid").UUID(s["id"])).variant
    long = " ".join(["Although the proposal has clear advantages, it would be rash to adopt it without careful consideration, because the consequences could be considerable."] * 4)
    r = client.post(f"/api/v1/level-test/attempts/{s['id']}/submit", headers=h, json=_answers(v, set(range(6)), set(range(6)), long, [long, long, long])).json()
    assert r["skills"]["reading"]["level"] == "C2"
    if r["overall_index"] >= 4:
        assert r["english_only"] is True


def test_writing_and_speaking_estimates_follow_quality():
    p = D.WRITING[0]["prompt"]
    assert level_test._writing_index("", 80, p)[0] == 0
    assert level_test._writing_index("I like lake. Lake is good. I go lake.", 80, p)[0] <= 1
    assert level_test._speaking_eval(["", "", ""])[0] == 0
    short = level_test._speaking_eval(["my name is Ana", "i get up", "i went to the sea"])[0]
    full = level_test._speaking_eval(["My name is Ana and I live in a small town because my family is there. I work as a teacher, and I like it, although it is tiring. "
                                      "In my free time I usually read, or I walk with my friends when the weather is good."] * 3)[0]
    assert short <= 2 < full
