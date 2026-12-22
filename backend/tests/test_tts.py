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


def _openai(calls, limit=None):
    import json

    def handler(request: httpx.Request) -> httpx.Response:
        if limit is not None and len(calls) >= limit:
            return httpx.Response(400, json={"error": {"code": "insufficient_quota", "message": "secret text"}})
        calls.append(json.loads(request.read()))
        return httpx.Response(200, content=b"OA")
    return httpx.Client(transport=httpx.MockTransport(handler))


def test_ielts_sets_openai_pays_once_and_stops_on_error(monkeypatch, seeded, db):
    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    monkeypatch.setattr(tts.openai_tts, "active", lambda: False)
    monkeypatch.setattr(tts.eleven, "active", lambda: False)
    full = db.scalar(select(IeltsTest).where(IeltsTest.slug == "set-01-listening"))
    tts.generate_for_test(db, full, _mock([]))
    google = {r.part_index: r.data for r in db.scalars(select(IeltsAudio).where(IeltsAudio.test_id == full.id))}
    monkeypatch.setattr(tts, "_ielts_set_tests", lambda db_, real=tts._ielts_set_tests: [t for t in real(db_) if t.content["set"] == 1])

    monkeypatch.setattr(get_settings(), "openai_api_key", SecretStr("oa"))
    monkeypatch.setattr(tts.eleven, "active", lambda: True)  # the site's own provider stays ElevenLabs
    turns = len(tts.parse_script(full.content["parts"][0]["transcript"]))
    out = tts.generate_ielts_openai(db, _openai([], limit=turns))  # the credits run out in the second section
    assert out == {"made": 1, "copied": 0, "skipped": 0, "failed": 1}
    rows = {r.part_index: r.data for r in db.scalars(select(IeltsAudio).where(IeltsAudio.test_id == full.id))}
    assert rows[0].startswith(b"OA") and all(rows[i] == google[i] for i in (1, 2, 3))  # the rest still plays the old recording
    assert tts.status(db)["ielts_openai"]["error"] == "OpenAI TTS returned 400 (insufficient_quota)"

    assert tts.generate_ielts_openai(db, _openai([])) == {"made": 3, "copied": 4, "skipped": 1, "failed": 0}
    assert tts.generate_ielts_openai(db, _openai([])) == {"made": 0, "copied": 0, "skipped": 8, "failed": 0}
    st = tts.status(db)
    assert st["ielts_openai"] == {"configured": True, "total": 96, "ready": 8, "error": None}
    assert all(p["state"] == "ready" for t in st["tests"] if t["slug"].startswith("set-01-") for p in t["parts"])
    assert tts.generate_for_test(db, full, _mock([])) == {"made": 0, "skipped": 4}  # "Generate missing" does not replace them


def test_ielts_openai_voices_and_talks():
    from app.seed.ielts_sets import TESTS

    for t in TESTS:
        if t["skill"] == "listening":
            for p in t["content"]["parts"]:
                voices = [v for v, _ in tts.openai_voices(p, tts.parse_script(p["transcript"])).values()]
                assert len(set(voices)) == len(voices), t["slug"]
    calls = []
    talk = next(t for t in TESTS if t["slug"] == "set-10-listening")["content"]["parts"][1]  # has "Clothing:" in the middle of the talk
    get_settings().openai_api_key, old = SecretStr("oa"), get_settings().openai_api_key
    try:
        tts.synthesize_ielts_openai(talk, _openai(calls))
    finally:
        get_settings().openai_api_key = old
    assert {c["voice"] for c in calls} == {"marin"} and any("Clothing:" in c["input"] for c in calls)


def test_silent_frames_match_the_clip_format():
    clip = bytes([0xFF, 0xF3, 0x84, 0xC4]) + bytes(188)  # MPEG-2 Layer III, 24 kHz, 64 kbps
    gap = tts.openai_tts.silence_like(clip, 480)
    assert len(gap) == 20 * 192 and gap[:4] == bytes([0xFF, 0xF3, 0x84, 0xC4])
    assert tts.openai_tts.silence_like(b"MP3", 400) == b""


ELEVEN_ROSTER = [{"id": i, "name": i, "g": g, "accent": a, "child": False} for i, g, a in
                 [("alice", "f", "en-GB"), ("lily", "f", "en-GB"), ("bella", "f", "en-US"), ("george", "m", "en-GB"), ("daniel", "m", "en-GB"), ("roger", "m", "en-US")]]


class _Eleven:
    """A fake ElevenLabs account that bills one credit per character sent."""
    def __init__(self, left):
        self.limit, self.used, self.formats = left, 0, set()

    def client(self):
        import json

        def handler(request: httpx.Request) -> httpx.Response:
            if request.url.path.endswith("/subscription"):
                return httpx.Response(200, json={"character_count": self.used, "character_limit": self.limit})
            self.used += len(json.loads(request.read())["text"])
            self.formats.add(request.url.params["output_format"])
            return httpx.Response(200, content=b"EL")
        return httpx.Client(transport=httpx.MockTransport(handler))


def test_ielts_sets_eleven_stays_within_the_credits(monkeypatch, seeded, db):
    monkeypatch.setattr(get_settings(), "elevenlabs_api_key", SecretStr("el"))
    monkeypatch.setattr(tts.eleven, "roster", lambda: ELEVEN_ROSTER)
    acct = _Eleven(13000)
    assert tts.generate_ielts_eleven(db, acct.client()) == {"made": 4, "copied": 4, "skipped": 0, "waiting": 11, "failed": 0}
    assert 9000 < acct.used <= 13000 and acct.formats == {"mp3_44100_64"}  # only Set 11 fits; Set 12 needs more than what is left after it
    st = tts.status(db)["ielts_eleven"]
    assert st["ready"] == 8 and st["total"] == 96 and st["error"].startswith("11 sets are waiting for credits")

    before = acct.used
    assert tts.generate_ielts_eleven(db, acct.client())["made"] == 0 and acct.used == before  # pressing again spends nothing
    acct.limit = 10**6
    assert tts.generate_ielts_eleven(db, acct.client()) == {"made": 44, "copied": 44, "skipped": 8, "waiting": 0, "failed": 0}
    st = tts.status(db)
    assert st["ielts_eleven"]["ready"] == 96 and st["ielts_eleven"]["error"] is None
    assert acct.used == sum(tts.ielts_eleven_cost(p) for t in tts._ielts_set_tests(db) if "part_of" not in t.content for p in t.content["parts"])
    full = db.scalar(select(IeltsTest).where(IeltsTest.slug == "set-01-listening"))
    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    assert tts.generate_for_test(db, full, _mock([])) == {"made": 0, "skipped": 4}


def test_ielts_sets_eleven_spends_nothing_when_credits_are_unknown(monkeypatch, seeded, db):
    monkeypatch.setattr(get_settings(), "elevenlabs_api_key", SecretStr("el"))
    monkeypatch.setattr(tts.eleven, "roster", lambda: ELEVEN_ROSTER)
    calls = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request.url.path)
        return httpx.Response(401, json={"detail": {"status": "missing_permissions"}})
    out = tts.generate_ielts_eleven(db, httpx.Client(transport=httpx.MockTransport(handler)))
    assert out["failed"] == 1 and out["made"] == 0 and calls == ["/v1/user/subscription"]
    assert "missing_permissions" in tts.status(db)["ielts_eleven"]["error"]


def test_ielts_speakers_never_share_an_eleven_voice():
    from app.seed.ielts_sets import TESTS

    for t in TESTS:
        if t["skill"] == "listening":
            for p in t["content"]["parts"]:
                turns = tts._ielts_turns(p)
                planned = tts.voice_map(p, turns)
                ids = tts.eleven.translate_all({sp: planned[sp] for sp, _ in turns}, ELEVEN_ROSTER)
                assert len(set(ids.values())) == len(ids), t["slug"]


def test_ielts_sets_eleven_paid_run_stops_when_refused_and_continues(monkeypatch, seeded, db):
    monkeypatch.setattr(get_settings(), "elevenlabs_api_key", SecretStr("el"))
    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    monkeypatch.setattr(tts.eleven, "roster", lambda: ELEVEN_ROSTER)
    calls = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(str(request.url))
        if len(calls) > 100:
            return httpx.Response(401, json={"detail": {"status": "quota_exceeded"}})
        return httpx.Response(200, content=b"EL")
    out = tts.generate_ielts_eleven(db, httpx.Client(transport=httpx.MockTransport(handler)), paid=True)
    assert out["failed"] == 1 and out["made"] >= 1 and not any("subscription" in c or "google" in c for c in calls)
    assert "quota_exceeded" in tts.status(db)["ielts_eleven"]["error"]
    out2 = tts.generate_ielts_eleven(db, _Eleven(0).client(), paid=True)
    assert out["made"] + out2["made"] == 48 and tts.status(db)["ielts_eleven"]["ready"] == 96
