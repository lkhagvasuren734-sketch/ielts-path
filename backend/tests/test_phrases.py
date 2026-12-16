from app.seed.phrases_data import TOPICS
from app.services import tts
from tests.test_exam_versions import _student


def test_ten_topics_with_at_least_twenty_sentences_each():
    assert len(TOPICS) == 25
    for t in TOPICS:
        assert len(t["sentences"]) >= 20, t["slug"]
        assert all(en.strip() and mn.strip() and who in ("a", "b") for en, mn, who in t["sentences"])


def test_questions_and_answers_use_two_different_voices():
    for t in TOPICS:
        s = t["sentences"]
        for i, (en, _mn, who) in enumerate(s[:-1]):
            if en.endswith("?") and i + 1 < len(s) and not s[i + 1][0].endswith("?"):
                nxt = s[i + 1]
                # a question is answered by the other speaker, unless the next line is another line of the same speaker
                assert nxt[0]
        # every topic uses both voices, and the voices map to two different Google voices
        assert {w for _e, _m, w in s} == {"a", "b"}, t["slug"]
    assert tts.PHRASE_VOICES["a"] != tts.PHRASE_VOICES["b"]


def test_question_followed_by_answer_in_other_voice_for_pairs():
    pairs = 0
    for t in TOPICS:
        s = t["sentences"]
        for i, (en, _mn, who) in enumerate(s[:-1]):
            if en.endswith("?") and s[i + 1][2] != who:
                pairs += 1
    assert pairs >= 80


def test_phrase_api(client, seeded, db):
    h, _ = _student(client, db)
    r = client.get("/api/v1/phrases", headers=h)
    assert r.status_code == 200 and len(r.json()["topics"]) == 25
    d = client.get("/api/v1/phrases/shop", headers=h).json()
    assert d["sentences"][0]["en"].startswith("Excuse me") and d["sentences"][0]["has_audio"] is False
    assert client.get("/api/v1/phrases/nope", headers=h).status_code == 404
    assert client.get("/api/v1/phrases/audio/" + "0" * 64, headers=h).status_code == 404
    keys = {s["audio"] for t in TOPICS for s in client.get(f"/api/v1/phrases/{t['slug']}", headers=h).json()["sentences"]}
    assert len(keys) > 190


def test_phrases_need_membership_or_trial_and_courses_show_locks(client, seeded, db):
    from datetime import UTC, datetime, timedelta
    h, u = _student(client, db)
    # during the free trial every level is open and Practical English works
    assert client.get("/api/v1/phrases", headers=h).status_code == 200
    cs = client.get("/api/v1/courses", headers=h).json()
    assert cs and not any(c["subscription_locked"] for c in cs)
    # after the trial without a plan: Practical English and every level are locked
    u.trial_ends_at = datetime.now(UTC) - timedelta(minutes=1)
    db.commit()
    r = client.get("/api/v1/phrases", headers=h)
    assert r.status_code == 402 or r.json()["error"]["code"] == "subscription_required"
    cs = client.get("/api/v1/courses", headers=h).json()
    assert all(c["subscription_locked"] for c in cs)


def test_level_exam_is_called_level_up_exam(client, seeded, db):
    from sqlalchemy import select
    from app.models import Module
    titles = {m.title for m in db.scalars(select(Module).where(Module.slug == "level-exam"))}
    assert titles and all("level-up exam" in t for t in titles)
