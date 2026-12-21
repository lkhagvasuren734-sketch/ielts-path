"""Listening audio standards: speed and accents by level, a voice for every character, pauses, spoken numbers, sample recordings."""
import json

import httpx
from pydantic import SecretStr
from sqlalchemy import select

from app.core.config import get_settings
from app.models import Exercise, ExerciseAudio
from app.services import audio_style, tts


def test_speed_and_accents_follow_the_level_table():
    assert [audio_style.LEVEL_SPEED[l] for l in ("A0", "A1", "A2", "B1", "B2", "C1", "C2")] == [0.75, 0.75, 0.85, 0.95, 1.0, 1.05, 1.05]
    assert audio_style.accents_for("A1") == ["en-GB", "en-US"] and audio_style.accents_for("A2") == ["en-GB", "en-US", "en-AU"]
    assert len(audio_style.accents_for("B1")) == 4  # the most Google's Chirp 3 HD voices offer in English


def test_numbers_times_prices_and_dates_are_spoken():
    s = audio_style.speakable("The train leaves at 10:15 and costs $80 on the 14th of June 2019. Tickets are 1,500 tugrik, 35% off.")
    assert "ten fifteen" in s and "eighty dollars" in s and "fourteenth" in s and "twenty nineteen" in s
    assert "one thousand five hundred" in s and "thirty-five per cent" in s and not any(c.isdigit() for c in s)
    assert audio_style.speakable("It is 9:00.") == "It is nine o'clock."


def test_every_character_has_a_different_voice_in_the_recordings_accent():
    v = audio_style.plan_voices(["Anna", "Tom", "Girl"], {"Anna": "f", "Tom": "m", "Girl": "f"}, "B1", "ex-1")
    assert len(set(v.values())) == 3
    assert len({x[:5] for x in v.values()}) == 1  # one accent for the whole recording at B1


def test_recording_uses_level_speed_pause_and_spoken_text(seeded, db, monkeypatch):
    bodies = []

    def handler(req: httpx.Request) -> httpx.Response:
        bodies.append(json.loads(req.content))
        return httpx.Response(200, json={"audioContent": "SUQz"})

    part = {"transcript": "Anna: The bus leaves at 9:30 from Ulaanbaatar. Tom: It costs $5.", "voices": {}, "parser": 2, "level": "A1", "key": "x"}
    data, voices = tts.synthesize_part(part, "k", httpx.Client(transport=httpx.MockTransport(handler)))
    assert len(bodies) == 2 and {b["audioConfig"]["speakingRate"] for b in bodies} == {0.75}
    assert "nine thirty" in bodies[0]["input"]["ssml"] and "five dollars" in bodies[1]["input"]["ssml"]
    assert '<break time="900ms"/>' in bodies[0]["input"]["ssml"]
    assert len(set(voices.values())) == 2

    # Google refusing the pause markup must not break generation: the request is repeated as plain text
    calls = []

    def refusing(req: httpx.Request) -> httpx.Response:
        b = json.loads(req.content)
        calls.append(b)
        return httpx.Response(400, json={}) if "ssml" in b["input"] else httpx.Response(200, json={"audioContent": "SUQz"})

    tts._extras_ok.update(ssml=True, pron=True)
    tts.synthesize_part(part, "k", httpx.Client(transport=httpx.MockTransport(refusing)))
    assert any("text" in c["input"] for c in calls)
    tts._extras_ok.update(ssml=True, pron=True)


def test_sample_recordings_cover_levels_and_accents(seeded, db, monkeypatch):
    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    client = httpx.Client(transport=httpx.MockTransport(lambda req: httpx.Response(200, json={"audioContent": "SUQz"})))
    rows = tts.samples_status(db)
    assert rows and {r["level"] for r in rows} >= {"A0", "A1", "A2", "B1", "B2", "C1"} and all(r["state"] == "none" for r in rows)
    assert {r["speed"] for r in rows if r["level"] == "A1"} == {0.75}
    r = tts.generate_samples(db, client)
    assert r["made"] == len(rows) and r["failed"] == 0
    assert all(x["state"] == "ready" for x in tts.samples_status(db))
    assert db.scalar(select(ExerciseAudio).limit(1)) is not None


def test_practical_voices_follow_the_characters_in_the_pictures():
    from app.seed.phrases_scenes import SCENE_PLAN, staff_gender
    from app.services import tts
    female = set(tts.PHRASE_FEMALE_STAFF)
    # the visitor is the same woman in every picture; the child in "kids" is a boy and never has the mother's voice
    assert tts.phrase_voice("shop", 0, "a") == tts.PHRASE_VOICES["a"]
    assert tts.phrase_voice("kids", 1, "a") == tts.PHRASE_CHILD_VOICE
    assert tts.phrase_voice("kids", 0, "b") in female
    # the other person: a woman's voice where the picture shows a woman, a man's where it shows a man
    assert staff_gender("online", 4) == "m" and tts.phrase_voice("online", 8, "b") not in female
    starts = [a for a, _ in SCENE_PLAN["interview"]]
    assert staff_gender("interview", 2) == "f" and tts.phrase_voice("interview", starts[2], "b") in female
    assert staff_gender("interview", 3) == "m" and tts.phrase_voice("interview", starts[3], "b") not in female
    assert staff_gender("visa", 5) == "f" and staff_gender("visa", 4) == "m"


def test_boy_and_girl_get_young_sounding_voices():
    from app.services import tts
    seen = {}

    def fake(client, key, voice, text, pause, rate=None, pause_ms=None, pron=None, **kw):
        seen[text] = voice
        return b"x"

    import app.services.tts as mod
    orig = mod._synthesize
    mod._synthesize = fake
    try:
        tts.synthesize_part({"transcript": "Secretary: What is your name? Boy: Chris. Secretary: Who is she? Girl: My sister.", "level": "A1", "key": "k"}, "key", None)
    finally:
        mod._synthesize = orig
    assert seen["Chris."].endswith("-Puck#kid") and seen["My sister."].endswith("-Leda#kid")
    assert not seen["What is your name?"].endswith("#kid") and seen["What is your name?"] != seen["Chris."].replace("#kid", "")
