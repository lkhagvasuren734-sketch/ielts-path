import httpx

from app.core.config import get_settings
from app.services import eleven, tts

ROSTER = [
    {"id": "f-uk", "name": "A", "g": "f", "accent": "en-GB", "child": False},
    {"id": "f-us", "name": "B", "g": "f", "accent": "en-US", "child": False},
    {"id": "m-uk", "name": "C", "g": "m", "accent": "en-GB", "child": False},
    {"id": "m-uk2", "name": "D", "g": "m", "accent": "en-GB", "child": False},
    {"id": "kid", "name": "E", "g": "m", "accent": "en-GB", "child": True},
]


def test_translate_gender_and_accent():
    assert eleven.translate("en-GB-Chirp3-HD-Aoede", ROSTER) == "f-uk"
    assert eleven.translate("en-US-Chirp3-HD-Aoede", ROSTER) == "f-us"
    assert eleven.translate("en-GB-Chirp3-HD-Charon", ROSTER) == "m-uk"
    assert eleven.translate("en-GB-Chirp3-HD-Puck", ROSTER) == "m-uk2"  # a second male voice for a second character
    assert eleven.translate("en-GB-Chirp3-HD-Kore", ROSTER) == "f-uk"  # adult roster never gives the child's voice
    assert eleven.child_voice(ROSTER) == "kid"


def test_entry_from_api_labels():
    e = eleven._entry({"voice_id": "x", "name": "Tom", "labels": {"gender": "male", "accent": "british", "age": "young", "descriptive": "boy"}})
    assert e == {"id": "x", "name": "Tom", "g": "m", "accent": "en-GB", "child": True}
    assert eleven._entry({"voice_id": "y", "labels": {}}) is None


def test_synthesize_request(monkeypatch):
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        seen["key"] = request.headers["xi-api-key"]
        seen["body"] = request.content.decode()
        return httpx.Response(200, content=b"MP3")

    monkeypatch.setenv("ELEVENLABS_API_KEY", "test-key")
    monkeypatch.setenv("TTS_PROVIDER", "elevenlabs")
    get_settings.cache_clear()
    try:
        client = httpx.Client(transport=httpx.MockTransport(handler))
        monkeypatch.setattr(eleven, "roster", lambda: ROSTER)
        assert eleven.active()
        out = tts._synthesize(client, "-", "en-GB-Chirp3-HD-Charon", "Hello there.", True, rate=0.9, pause_ms=900)
        assert out == b"MP3"
        assert seen["url"].startswith("https://api.elevenlabs.io/v1/text-to-speech/m-uk?")
        assert seen["key"] == "test-key"
        assert '"speed":0.9' in seen["body"].replace(" ", "") and "break" in seen["body"]
        eleven_hash = tts.script_hash({"transcript": "x"})
    finally:
        monkeypatch.undo()
        get_settings.cache_clear()
    assert not eleven.active()
    assert tts.script_hash({"transcript": "x"}) != eleven_hash  # switching provider regenerates the recordings


def test_openai_tts_and_feedback(monkeypatch):
    import json

    from app.services import openai_tts
    from app.services.ai.openai_provider import OpenAIProvider
    from app.services.ai.provider import SpeakingTask, WithFallback, AIFailed

    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["auth"] = request.headers["authorization"]
        body = json.loads(request.content)
        seen["body"] = body
        if request.url.path.endswith("/speech"):
            return httpx.Response(200, content=b"MP3")
        return httpx.Response(200, json={"model": "m", "choices": [{"finish_reason": "stop", "message": {"content": json.dumps(SPEAKING)}}],
                                         "usage": {"prompt_tokens": 1, "completion_tokens": 2}})

    SPEAKING = {"estimated_band": 5.5, "cefr_estimate": "B1", "summary_en": "a", "summary_mn": "б", "criteria": [], "strengths_en": [], "strengths_mn": [],
                "corrections": [], "next_steps_en": [], "next_steps_mn": [], "useful_phrases": []}
    monkeypatch.setenv("OPENAI_API_KEY", "oa-key")
    monkeypatch.setenv("TTS_PROVIDER", "openai")
    get_settings.cache_clear()
    try:
        client = httpx.Client(transport=httpx.MockTransport(handler))
        assert openai_tts.active()
        assert tts._synthesize(client, "-", "en-GB-Chirp3-HD-Aoede", "Hi.", False, rate=0.9) == b"MP3"
        assert seen["body"]["voice"] in openai_tts.FEMALE and "British" in seen["body"]["instructions"] and seen["body"]["speed"] == 0.9
        tts._synthesize(client, "-", "oa:child", "Hi.", False)
        assert seen["body"]["voice"] == openai_tts.CHILD and "young boy" in seen["body"]["instructions"]
        p = OpenAIProvider("oa-key", "gpt-x", 5, client)
        res = p.speaking_feedback(SpeakingTask("part1", "q", "I like music", 10, "B1", 6.0))
        assert res.data.estimated_band == 5.5 and seen["auth"] == "Bearer oa-key"

        class Bad:
            name = "bad"
            def speaking_feedback(self, t): raise AIFailed("x")
        assert WithFallback(Bad(), p).speaking_feedback(SpeakingTask("part1", "q", "I like music", 10, "B1", 6.0)).model == "m"
    finally:
        monkeypatch.undo()
        get_settings.cache_clear()


def test_word_images(client_db=None):
    import base64
    import json

    from sqlalchemy import select

    from app.db.session import SessionLocal
    from app.models import SpeechClip, Vocabulary
    from app.models.enums import CEFRLevel
    from app.services import word_images

    def handler(request: httpx.Request) -> httpx.Response:
        assert request.headers["authorization"] == "Bearer oa-key"
        assert "no text" in json.loads(request.content)["prompt"]
        return httpx.Response(200, json={"data": [{"b64_json": base64.b64encode(b"WEBP").decode()}]})

    import os
    os.environ["OPENAI_API_KEY"] = "oa-key"
    get_settings.cache_clear()
    try:
        with SessionLocal() as db:
            v = Vocabulary(word="zzcat", part_of_speech="noun", cefr_level=CEFRLevel.A1, definition_en="a small pet animal")
            db.add(v)
            db.commit()
            client = httpx.Client(transport=httpx.MockTransport(handler))
            n = word_images.candidates(db)
            res = word_images.generate(db, len(n), client)
            assert res["made"] >= 1 and res["failed"] == 0
            assert word_images.get_image(db, v.id) == b"WEBP"
            assert word_images.with_images(db, [v]) == {v.id: True}
            assert word_images.generate(db, 5, client)["made"] == 0  # nothing left to do
            db.delete(db.scalar(select(SpeechClip).where(SpeechClip.key == word_images.image_key(v))))
            db.delete(v)
            db.commit()
    finally:
        os.environ.pop("OPENAI_API_KEY", None)
        get_settings.cache_clear()
