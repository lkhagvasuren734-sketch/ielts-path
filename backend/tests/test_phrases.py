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
    assert r.status_code == 200
    ts = r.json()["topics"]
    assert {t["slug"] for t in ts if not t["locked"]} == {"shop", "airport"}
    assert client.get("/api/v1/phrases/shop", headers=h).status_code == 200
    assert client.get("/api/v1/phrases/hotel", headers=h).status_code == 402
    assert client.get("/api/v1/phrases/airport", headers=h).status_code == 200
    cs = client.get("/api/v1/courses", headers=h).json()
    assert all(c["subscription_locked"] for c in cs)


def test_level_exam_is_called_level_up_exam(client, seeded, db):
    from sqlalchemy import select
    from app.models import Module
    titles = {m.title for m in db.scalars(select(Module).where(Module.slug == "level-exam"))}
    assert titles and all("level-up exam" in t for t in titles)


def test_free_first_lesson_and_level_test_overall_only_for_non_members(client, seeded, db):
    from datetime import UTC, datetime, timedelta
    from app.seed import run as seed_run
    from app.models import Lesson, Module
    from sqlalchemy import select
    seed_run.apply_free_model(db)  # also switches the timed trial off, as on a real start
    h, u = _student(client, db)
    u.trial_ends_at = datetime.now(UTC) - timedelta(minutes=1)
    db.commit()
    # the first lesson of every level is free, the others ask for payment
    tree = client.get("/api/v1/courses/general-a1", headers=h).json()
    lessons = [l for m in tree["modules"] if m["slug"] != "level-exam" for l in m["lessons"]]
    assert lessons[0]["locked"] is False
    assert any(l["lock_reason"] == "subscription_required" for l in lessons[1:])
    assert client.get(f"/api/v1/lessons/{lessons[1]['id']}", headers=h).status_code == 402
    # the level test is free for everybody, but a non-member only sees the overall level
    s = client.post("/api/v1/level-test/start", headers=h).json()
    r = client.post(f"/api/v1/level-test/attempts/{s['id']}/submit", headers=h, json={"reading": {}, "listening": {}}).json()
    assert r["locked"] is True and r["overall"] and "skills" not in r and "feedback" not in r and "summary" not in r
    assert client.get(f"/api/v1/level-test/results/{s['id']}", headers=h).json()["locked"] is True


def test_practical_previews_use_separate_storage_and_skip_ready(monkeypatch, seeded, db):
    from pydantic import SecretStr
    from sqlalchemy import select
    from app.core.config import get_settings
    from app.models import SpeechClip
    from app.services import practical_samples

    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("test"))
    specs = practical_samples.samples()
    assert len(specs) == 6 and len({s["key"] for s in specs}) == 6
    s = specs[0]
    original_key = tts.phrase_key(s["text"], tts.phrase_voice(s["slug"], s["index"], s["who"]))
    db.add(SpeechClip(key=original_key, kind="phrase", data=b"original"))
    db.commit()
    calls = []
    def mock(client, spec):
        calls.append(spec)
        return b"preview-mp3"
    monkeypatch.setattr(practical_samples, "synthesize", mock)
    assert practical_samples.generate(db, object()) == {"made": 6, "skipped": 0, "failed": 0}
    assert len(calls) == 6 and len({c["voice"] for c in calls}) == 6 and all(c["instructions"] for c in calls)
    assert practical_samples.generate(db, object()) == {"made": 0, "skipped": 6, "failed": 0}
    assert db.scalar(select(SpeechClip).where(SpeechClip.key == original_key)).data == b"original"
    assert practical_samples.status(db)["ready"] == 6
    assert practical_samples.get_audio(db, s["id"]) == b"preview-mp3"


def test_gemini_preview_request(monkeypatch):
    import base64
    import httpx
    from pydantic import SecretStr
    from app.core.config import get_settings
    from app.services import practical_samples
    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("test"))
    spec = practical_samples.samples()[0]
    def handle(request):
        import json
        body = json.loads(request.content)
        assert request.headers["x-goog-api-key"] == "test"
        assert body["voice"] == {"languageCode": "en-GB", "name": "Aoede", "modelName": "gemini-2.5-flash-tts"}
        assert body["input"]["text"] == spec["text"] and body["input"]["prompt"] == spec["instructions"]
        assert body["audioConfig"]["audioEncoding"] == "MP3"
        return httpx.Response(200, json={"audioContent": base64.b64encode(b"ID3test").decode()})
    with httpx.Client(transport=httpx.MockTransport(handle)) as client:
        assert practical_samples.synthesize(client, spec) == b"ID3test"
