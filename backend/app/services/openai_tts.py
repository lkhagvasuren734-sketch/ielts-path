"""OpenAI text-to-speech as a third voice provider (POST /v1/audio/speech).

Key: OPENAI_API_KEY (Render env only). The audio code keeps choosing Google voice names (gender + accent); `translate()`
maps them to an OpenAI voice and `instructions()` asks for the accent, since OpenAI voices have no fixed accent."""
import hashlib
import re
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


# IELTS tests: OpenAI recommends marin and cedar for quality, so the first woman and the first man of a recording get them
IELTS_VOICES = {"f": ["marin", "coral", "sage", "shimmer"], "m": ["cedar", "ash", "onyx", "echo"]}


def configured() -> bool:
    """A key is set, whichever provider makes the other recordings."""
    s = get_settings()
    return bool(s.openai_api_key and s.openai_api_key.get_secret_value().strip())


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


def _error_code(r: httpx.Response) -> str:
    """OpenAI's short error code, such as insufficient_quota; never the message, which can quote part of the key."""
    try:
        code = r.json()["error"]["code"]
    except (ValueError, KeyError, TypeError):
        return ""
    return f" ({code})" if isinstance(code, str) and re.fullmatch(r"[a-z][a-z_]{1,63}", code) else ""


def ielts_instructions(locale: str, talk: bool) -> str:
    how = "giving a talk" if talk else "in a conversation"
    return (f"Speak with a {ACCENT.get(locale, 'British')} accent, as an adult {how} in an IELTS Listening test. Sound natural, at a normal, steady pace. "
            "Say names, numbers and spelled-out letters clearly. Read exactly the words given.")


def silence_like(mp3: bytes, ms: int) -> bytes:
    """Silent MP3 frames in the same format as `mp3`, to put a pause after a speaker without re-encoding."""
    start = 0
    if mp3[:3] == b"ID3" and len(mp3) > 10:
        start = 10 + (mp3[6] << 21 | mp3[7] << 14 | mp3[8] << 7 | mp3[9])
    head = mp3[start:start + 4]
    if len(head) < 4 or head[0] != 0xFF or head[1] & 0xE6 != 0xE2:  # not Layer III: no pause rather than a broken file
        return b""
    version, rate_index, bitrate_index = head[1] >> 3 & 3, head[2] >> 2 & 3, head[2] >> 4
    if version == 1 or rate_index == 3 or not 0 < bitrate_index < 15:
        return b""
    rate = (44100, 48000, 32000)[rate_index] // {3: 1, 2: 2, 0: 4}[version]
    kbps = ((0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320) if version == 3
            else (0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160))[bitrate_index]
    samples = 1152 if version == 3 else 576
    size = samples // 8 * kbps * 1000 // rate
    frame = bytes([0xFF, head[1] | 1, head[2] & 0xFD, head[3]]) + bytes(size - 4)  # no checksum, no padding, empty audio
    return frame * round(ms / 1000 * rate / samples)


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
                raise AppError("tts_failed", f"OpenAI TTS returned {r.status_code}{_error_code(r)}", 502, "Дуу үүсгэхэд алдаа гарлаа")
            return r.content
        except httpx.HTTPError as e:
            last = e
    raise AppError("tts_failed", f"OpenAI TTS unreachable: {last}", 502, "Дуу үүсгэхэд алдаа гарлаа")
