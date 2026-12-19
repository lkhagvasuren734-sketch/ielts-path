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
