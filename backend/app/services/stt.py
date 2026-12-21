"""Speech to text with OpenAI (POST /v1/audio/transcriptions). Key: OPENAI_API_KEY (Render env only).

The browser records the student's answer and sends the audio here; the text goes back into the transcript box and the
student can still edit it. The recording itself is not stored."""
import logging

import httpx

from app.core.config import get_settings
from app.core.errors import AppError

log = logging.getLogger(__name__)
URL = "https://api.openai.com/v1/audio/transcriptions"
MAX_BYTES = 8 * 1024 * 1024
PROMPT = "A learner of English answering an IELTS speaking question. Transcribe exactly what was said, including grammar mistakes and hesitations. Do not correct anything."


def enabled() -> bool:
    s = get_settings()
    return s.stt_provider.lower() == "openai" and bool(s.openai_api_key)


def transcribe(audio: bytes, filename: str, content_type: str, client: httpx.Client | None = None) -> str:
    s = get_settings()
    if not enabled():
        raise AppError("stt_not_configured", "Server speech recognition is not enabled", 503, "Дуу таних үйлчилгээ идэвхжээгүй байна")
    if not audio or len(audio) > MAX_BYTES:
        raise AppError("audio_too_large", "Audio is empty or longer than allowed", 413, "Бичлэг хоосон эсвэл хэт урт байна")
    own = client is None
    client = client or httpx.Client(timeout=120)
    try:
        r = client.post(URL, headers={"Authorization": f"Bearer {s.openai_api_key.get_secret_value()}"},
                        data={"model": s.openai_stt_model, "language": "en", "prompt": PROMPT, "response_format": "json"},
                        files={"file": (filename or "answer.webm", audio, content_type or "audio/webm")})
    except httpx.HTTPError as e:
        log.warning("OpenAI transcription unreachable: %s", type(e).__name__)
        raise AppError("stt_failed", "Speech recognition is unreachable", 502, "Дуу таних үйлчилгээтэй холбогдож чадсангүй")
    finally:
        if own:
            client.close()
    if r.status_code != 200:
        log.warning("OpenAI transcription failed (status %s)", r.status_code)
        raise AppError("stt_failed", f"Speech recognition returned {r.status_code}", 502, "Дуу таньж чадсангүй")
    return (r.json().get("text") or "").strip()
