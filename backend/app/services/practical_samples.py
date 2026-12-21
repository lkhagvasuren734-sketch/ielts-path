"""Six admin-only, non-destructive expressive Practical English audio previews."""
import hashlib
import json
import logging

import httpx
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.errors import AppError, not_found
from app.models import SpeechClip
from app.seed.phrases_data import TOPICS
from app.services import openai_tts

log = logging.getLogger(__name__)
SLUG = "practical-previews"
KIND = "phrase-preview"
VERSION = 1

# Actual first two cards in each scene. A separate voice and delivery for each character.
PLAN = (
    ("shop", 0, "Customer", "en-GB", "coral", 0.95, "Polite and curious. Gently stress 'shoe shop'; use natural rising or falling question intonation."),
    ("shop", 1, "Shop assistant", "en-GB", "sage", 0.98, "Warm, conversational and helpful. Give directions naturally, with a small pause after 'floor'."),
    ("work", 0, "Colleague", "en-US", "echo", 0.98, "Friendly, welcoming, upbeat but not exaggerated. Greet the new colleague sincerely, then ask the question."),
    ("work", 1, "New colleague", "en-US", "nova", 0.95, "Friendly and slightly tentative, like a person meeting a coworker for the first time."),
    ("restaurant", 0, "Guest", "en-AU", "shimmer", 0.96, "Relaxed, pleasant and polite, as if arriving for dinner. Use natural connected speech."),
    ("restaurant", 1, "Waiter", "en-AU", "ash", 0.98, "Welcoming and professional, with warm enthusiasm and a natural question intonation."),
)

ACCENTS = {"en-GB": "British (southern England)", "en-US": "General American", "en-AU": "Australian"}
_error: str | None = None


def configured() -> bool:
    return bool(get_settings().openai_api_key)


def samples() -> list[dict]:
    topics = {t["slug"]: t for t in TOPICS}
    result = []
    for slug, index, character, accent, voice, rate, delivery in PLAN:
        topic = topics[slug]
        text, _, who = topic["sentences"][index]
        instructions = (
            f"Speak as the {character.lower()} in an everyday conversation, using a {ACCENTS[accent]} accent. "
            f"{delivery} Sound like a real person talking to another person, not a narrator or a language robot. "
            "Use connected speech, natural rhythm, clear but unstressed function words and a brief natural pause where appropriate. "
            "Do not over-enunciate, add words, or read the instructions. Speak only the provided sentence."
        )
        spec = {"version": VERSION, "model": get_settings().openai_tts_model, "text": text, "voice": voice, "rate": rate, "instructions": instructions, "id": f"{slug}-{index}"}
        key = hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()
        result.append({**spec, "key": key, "slug": slug, "index": index, "who": who, "topic": topic["title"], "character": character, "accent": ACCENTS[accent]})
    return result


def status(db: Session) -> dict:
    from app.services import tts

    original = tts.phrase_keys_ready(db)
    have = set(db.scalars(select(SpeechClip.key).where(SpeechClip.kind == KIND)).all())
    items = []
    for s in samples():
        original_key = tts.phrase_key(s["text"], tts.phrase_voice(s["slug"], s["index"], s["who"]))
        items.append({k: s[k] for k in ("id", "topic", "character", "accent", "text", "voice", "rate") } | {
            "ready": s["key"] in have,
            "original_key": original_key if original_key in original else None,
        })
    return {"configured": configured(), "total": len(items), "ready": sum(s["ready"] for s in items), "items": items, "error": _error}


def generate(db: Session, client: httpx.Client | None = None) -> dict:
    """Generate at most six preview clips; never overwrite or change student recordings."""
    global _error
    if not configured():
        _error = "OPENAI_API_KEY is not set"
        return {"made": 0, "skipped": 0, "failed": len(PLAN)}
    _error = None
    made = skipped = failed = 0
    own = client is None
    client = client or httpx.Client(timeout=60)
    try:
        have = set(db.scalars(select(SpeechClip.key).where(SpeechClip.kind == KIND)).all())
        for s in samples():
            if s["key"] in have:
                skipped += 1
                continue
            try:
                audio = openai_tts.synthesize(client, "en-GB-Chirp3-HD-Aoede", s["text"], s["rate"],
                                              voice_override=s["voice"], instructions_override=s["instructions"])
                if not audio:
                    raise AppError("tts_failed", "OpenAI returned empty sample audio", 502)
            except AppError as exc:
                _error = exc.message
                failed += 1
                log.warning("Practical English preview %s failed: %s", s["id"], _error)
                # Authentication, quota, or model failures would otherwise repeat six calls.
                if any(code in _error for code in ("returned 401", "returned 403", "returned 404", "returned 429")):
                    break
                continue
            db.add(SpeechClip(key=s["key"], kind=KIND, data=audio))
            db.commit()
            have.add(s["key"])
            made += 1
    finally:
        if own:
            client.close()
    return {"made": made, "skipped": skipped, "failed": failed}


def get_audio(db: Session, sample_id: str) -> bytes:
    item = next((s for s in samples() if s["id"] == sample_id), None)
    if item is None:
        raise not_found("Preview")
    clip = db.scalar(select(SpeechClip).where(SpeechClip.key == item["key"], SpeechClip.kind == KIND))
    if not clip:
        raise not_found("Preview audio")
    return clip.data
