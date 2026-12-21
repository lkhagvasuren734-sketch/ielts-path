"""OpenAI text-to-speech as a third voice provider (POST /v1/audio/speech).

Key: OPENAI_API_KEY (Render env only). The audio code keeps choosing Google voice names (gender + accent); `translate()`
maps them to an OpenAI voice and `instructions()` asks for the accent, since OpenAI voices have no fixed accent."""
import hashlib
import time

import httpx

from app.core.config import get_settings
from app.core.errors import AppError
from app.services import audio_style

URL = "https://api.openai.com/v1/audio/speech"
FEMALE = ["nova", "shimmer", "coral", "sage"]
MALE = ["onyx", "echo", "ash", "ballad", "fable"]
CHILD = "fable"
ACCENT = {"en-GB": "British (southern England)", "en-US": "General American", "en-AU": "Australian", "en-IN": "Indian English"}


def active() -> bool:
    s = get_settings()
    return s.tts_provider.lower() == "openai" and bool(s.openai_api_key)


def provider_tag() -> str:
    return "oa1"


def translate(google_voice: str) -> str:
    tail = google_voice.rsplit("-", 1)[-1]
    f = tail in audio_style.FEMALE_NAMES
    names = audio_style.FEMALE_NAMES if f else audio_style.MALE_NAMES
    pool = FEMALE if f else MALE
    idx = names.index(tail) if tail in names else int(hashlib.sha256(google_voice.encode()).hexdigest(), 16)
    return pool[idx % len(pool)]


def instructions(google_voice: str, child: bool = False) -> str:
    who = "a young boy" if child else "a clear, friendly adult"
    return f"Speak as {who} with a {ACCENT.get(google_voice[:5], 'British')} accent. Pronounce every word clearly for English learners and sound natural, not robotic."


def synthesize(client: httpx.Client, google_voice: str, text: str, rate: float | None = None, child: bool = False, *,
               voice_override: str | None = None, instructions_override: str | None = None) -> bytes:
    s = get_settings()
    if not s.openai_api_key:
        raise AppError("tts_not_configured", "OPENAI_API_KEY is not set", 503, "OPENAI_API_KEY тохируулаагүй байна")
    body = {"model": s.openai_tts_model, "voice": voice_override or (CHILD if child else translate(google_voice)), "input": text, "response_format": "mp3",
            "speed": max(0.25, min(4.0, float(rate or 1.0))), "instructions": instructions_override or instructions(google_voice, child)}
    last: Exception | None = None
    for attempt in range(3):
        try:
            r = client.post(URL, json=body, headers={"Authorization": f"Bearer {s.openai_api_key.get_secret_value()}"})
            if r.status_code in (429, 500, 503) and attempt < 2:
                time.sleep(1 + attempt)
                continue
            if r.status_code != 200:
                raise AppError("tts_failed", f"OpenAI TTS returned {r.status_code}", 502, "Дуу үүсгэхэд алдаа гарлаа")
            return r.content
        except httpx.HTTPError as e:
            last = e
    raise AppError("tts_failed", f"OpenAI TTS unreachable: {last}", 502, "Дуу үүсгэхэд алдаа гарлаа")
