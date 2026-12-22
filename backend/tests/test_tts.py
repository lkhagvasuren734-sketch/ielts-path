"""Listening audio: script parsing, voice choice, generation with a mocked Google endpoint, storage and the gated file route."""
import base64

import httpx
from pydantic import SecretStr
from sqlalchemy import select

from app.core.config import get_settings
from app.models import IeltsAudio, IeltsTest, User
from app.models.enums import Role
from app.services import tts
from tests.test_ielts_tests import register
from tests.conftest import auth_headers

BASE = "/api/v1/ielts-tests"
PART = {"transcript": "Guide: Welcome to the reserve.\nVisitor: Thank you.\nGuide: Please follow me & stay together.",
        "voices": {"Guide": "en-AU-Chirp3-HD-Leda"}}


def _mock(calls):
    def handler(request: httpx.Request) -> httpx.Response:
        body = request.read()
        import json
        j = json.loads(body)
        calls.append((j["voice"]["name"], j["input"].get("ssml") or j["input"]["text"], request.headers.get("X-Goog-Api-Key"), str(request.url)))
        return httpx.Response(200, json={"audioContent": base64.b64encode(b"MP3" + j["voice"]["name"].encode()).decode()})
    return httpx.Client(transport=httpx.MockTransport(handler))


def test_parse_and_voices():
    turns = tts.parse_script(PART["transcript"])
    assert turns[0] == ("Guide", "Welcome to the reserve.")
    v = tts.voice_map(PART, turns)
    assert v["Guide"] == "en-AU-Chirp3-HD-Leda" and v["Visitor"] != v["Guide"]


def test_chunking_keeps_requests_small():
    text = " ".join(["This is a sentence of moderate length."] * 400)
    assert all(len(c.encode()) <= tts.MAX_BYTES for c in tts._chunks(text))


def test_synthesis_uses_header_key_and_escapes_ssml():
    calls = []
    part = {**PART, "voices": {"Guide": "en-AU-Neural2-A"}}  # Neural2 voices take SSML; Chirp 3 HD voices take plain text
    data, voices = tts.synthesize_part(part, "secret-key", _mock(calls))
    assert len(calls) == 3 and data.startswith(b"MP3")
    assert all(c[2] == "secret-key" and "secret-key" not in c[3] for c in calls)  # key only in the header
    assert "&amp;" in calls[2][1] and "<break" in calls[0][1]
    assert calls[0][0] == "en-AU-Neural2-A"


def test_generate_stores_skips_and_regenerates(client, seeded, db, monkeypatch):
    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    t = db.scalar(select(IeltsTest).where(IeltsTest.slug == "set-01-listening-part-1"))
    calls = []
    assert tts.generate_for_test(db, t, _mock(calls)) == {"made": 1, "skipped": 0}
    n = len(calls)
    assert tts.generate_for_test(db, t, _mock(calls)) == {"made": 0, "skipped": 1} and len(calls) == n
    assert tts.generate_for_test(db, t, _mock(calls), force=True)["made"] == 1
    assert db.scalar(select(IeltsAudio).where(IeltsAudio.test_id == t.id)).data


def test_not_configured_refuses(client, seeded, db, monkeypatch):
    monkeypatch.setattr(get_settings(), "google_tts_api_key", None)
    t = db.scalar(select(IeltsTest).where(IeltsTest.skill == "listening"))
    try:
        tts.generate_for_test(db, t, _mock([]))
        raise AssertionError("should refuse")
    except Exception as e:
        assert getattr(e, "code", "") == "tts_not_configured"


def test_file_route_and_admin_endpoints(client, seeded, db, monkeypatch):
    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    h = register(client)
    h = auth_headers(h)
    slug = "set-01-listening-part-1"
    assert client.get(f"{BASE}/{slug}/audio/0/file", headers=h).status_code in (402, 404)  # no plan, or no file yet
    t = db.scalar(select(IeltsTest).where(IeltsTest.slug == slug))
    tts.generate_for_test(db, t, _mock([]))
    ah = auth_headers(register(client, email="admin@example.com", name="Admin"))
    u = db.scalar(select(User).where(User.email == "admin@example.com"))
    u.role = Role.admin
    db.commit()
    st = client.get("/api/v1/admin/ielts-audio", headers=ah).json()
    assert st["configured"] is True
    row = next(x for x in st["tests"] if x["slug"] == slug)
    assert row["parts"][0]["state"] == "ready"
    assert client.get("/api/v1/admin/ielts-audio", headers=h).status_code == 403
    r = client.get(f"{BASE}/{slug}/audio/0/file", headers=h)
    assert r.status_code in (200, 402)
    if r.status_code == 200:
        assert r.headers["content-type"] == "audio/mpeg" and r.content.startswith(b"MP3")
        body = client.get(f"{BASE}/{slug}", headers=h).json()
        assert body["parts"][0]["has_file"] is True and "voices" not in body["parts"][0]


def test_eleven_child_voice_falls_back_to_valid_google_voice(monkeypatch):
    from app.core.errors import AppError

    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    monkeypatch.setattr(tts.openai_tts, "active", lambda: False)
    monkeypatch.setattr(tts.eleven, "active", lambda: True)
    def unavailable(*args, **kwargs):
        raise AppError("tts_failed", "ElevenLabs quota exceeded", 502, "Unavailable")
    monkeypatch.setattr(tts.eleven, "synthesize", unavailable)
    calls = []
    data = tts._synthesize(_mock(calls), "k", "el:example-child-voice", "Hello!", False)
    assert data.startswith(b"MP3")
    assert calls[0][0] == tts.PHRASE_CHILD_VOICE


def test_compatible_google_ielts_recording_preserved(monkeypatch, seeded, db):
    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    monkeypatch.setattr(tts.openai_tts, "active", lambda: False)
    monkeypatch.setattr(tts.eleven, "active", lambda: False)
    test = db.scalar(select(IeltsTest).where(IeltsTest.slug == "set-01-listening-part-1"))
    assert tts.generate_for_test(db, test, _mock([]))["made"] == 1
    row = db.scalar(select(IeltsAudio).where(IeltsAudio.test_id == test.id))
    old_hash, old_data = row.script_hash, row.data
    monkeypatch.setattr(tts.eleven, "active", lambda: True)
    calls = []
    assert tts.generate_for_test(db, test, _mock(calls)) == {"made": 0, "skipped": 1}
    assert not calls
    assert row.script_hash == old_hash and row.data == old_data
    status = next(x for x in tts.status(db)["tests"] if x["slug"] == test.slug)
    assert status["parts"][0]["state"] == "ready"
    assert status["parts"][0]["google_compatible"] is True
    assert not tts.compatible_google_audio({**test.content["parts"][0], "transcript": "Changed."}, old_hash)


ELEVEN_ROSTER = [{"id": i, "name": i, "g": g, "accent": a, "child": False} for i, g, a in
                 [("alice", "f", "en-GB"), ("lily", "f", "en-GB"), ("bella", "f", "en-US"), ("george", "m", "en-GB"), ("daniel", "m", "en-GB"), ("roger", "m", "en-US")]]


def test_ielts_sets_upgrade_pays_once_and_stops_on_error(monkeypatch, seeded, db):
    from app.core.errors import AppError

    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    monkeypatch.setattr(tts.openai_tts, "active", lambda: False)
    monkeypatch.setattr(tts.eleven, "active", lambda: False)
    full = db.scalar(select(IeltsTest).where(IeltsTest.slug == "set-01-listening"))
    tts.generate_for_test(db, full, _mock([]))
    google = {r.part_index: r.data for r in db.scalars(select(IeltsAudio).where(IeltsAudio.test_id == full.id))}

    monkeypatch.setattr(tts.eleven, "active", lambda: True)
    monkeypatch.setattr(tts.eleven, "roster", lambda: ELEVEN_ROSTER)
    texts, google_calls = [], []
    turns = len(tts.parse_script(full.content["parts"][0]["transcript"]))

    def limited(client, vid, text, *a, **k):  # the credits run out in the second section
        if len(texts) >= turns:
            raise AppError("tts_failed", "TTS: ElevenLabs returned 401 (quota_exceeded)", 502, "x")
        texts.append(text)
        return b"EL"
    monkeypatch.setattr(tts.eleven, "synthesize", limited)
    out = tts.generate_ielts_eleven(db, _mock(google_calls), sets=frozenset((1,)))
    assert out == {"made": 1, "copied": 0, "skipped": 0, "failed": 1} and not google_calls
    rows = {r.part_index: r.data for r in db.scalars(select(IeltsAudio).where(IeltsAudio.test_id == full.id))}
    assert rows[0].startswith(b"EL") and all(rows[i] == google[i] for i in (1, 2, 3))  # the rest still plays the old recording
    assert "quota_exceeded" in tts.status(db)["ielts_eleven"]["error"]

    monkeypatch.setattr(tts.eleven, "synthesize", lambda client, vid, text, *a, **k: b"EL")
    assert tts.generate_ielts_eleven(db, _mock([]), sets=frozenset((1,))) == {"made": 3, "copied": 4, "skipped": 1, "failed": 0}
    assert tts.generate_ielts_eleven(db, _mock([]), sets=frozenset((1,))) == {"made": 0, "copied": 0, "skipped": 8, "failed": 0}
    st = tts.status(db)["ielts_eleven"]
    assert (st["ready"], st["total"], st["first_ready"], st["first_total"], st["error"]) == (8, 96, 8, 24, None)


def test_ielts_speakers_never_share_an_eleven_voice(monkeypatch):
    from app.seed.ielts_sets import TESTS

    for t in TESTS:
        if t["skill"] == "listening":
            for p in t["content"]["parts"]:
                turns = tts.parse_script(p["transcript"])
                voices = tts.voice_map(p, turns)
                ids = tts.eleven.translate_all({sp: voices[sp] for sp, _ in turns}, ELEVEN_ROSTER)
                assert len(set(ids.values())) == len(ids), t["slug"]
