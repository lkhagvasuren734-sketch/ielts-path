"""Six admin-only, non-destructive expressive Practical English audio previews."""
import base64
import binascii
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

log = logging.getLogger(__name__)
SLUG = "practical-previews"
KIND = "phrase-preview"
VERSION = 2
MODEL = "gemini-2.5-flash-tts"
ENDPOINT = "https://texttospeech.googleapis.com/v1/text:synthesize"

# Actual first two cards in each scene. A separate voice and delivery for each character.
PLAN = (
    ("shop", 0, "Customer", "en-GB", "Aoede", 0.95, "Polite and curious. Gently stress 'shoe shop'; use natural rising or falling question intonation."),
    ("shop", 1, "Shop assistant", "en-GB", "Charon", 0.98, "Warm, conversational and helpful. Give directions naturally, with a small pause after 'floor'."),
    ("work", 0, "Colleague", "en-US", "Puck", 0.98, "Friendly, welcoming, upbeat but not exaggerated. Greet the new colleague sincerely, then ask the question."),
    ("work", 1, "New colleague", "en-US", "Kore", 0.95, "Friendly and slightly tentative, like a person meeting a coworker for the first time."),
    ("restaurant", 0, "Guest", "en-AU", "Leda", 0.96, "Relaxed, pleasant and polite, as if arriving for dinner. Use natural connected speech."),
    ("restaurant", 1, "Waiter", "en-AU", "Orus", 0.98, "Welcoming and professional, with warm enthusiasm and a natural question intonation."),
)

ACCENTS = {"en-GB": "British (southern England)", "en-US": "General American", "en-AU": "Australian"}
_error: str | None = None


def configured() -> bool:
    return bool(get_settings().google_tts_api_key)


def samples() -> list[dict]:
    topics = {t["slug"]: t for t in TOPICS}
    result = []
    for slug, index, character, accent, voice, rate, delivery in PLAN:
        topic = topics[slug]
        text, _, who = topic["sentences"][index]
        instructions = (
            f"Speak as the {character.lower()} in an everyday conversation, using a {ACCENTS[accent]} accent. "
            f"{delivery} Use a relaxed conversational pace, approximately {rate:.2f} times ordinary speech. Sound like a real person talking to another person, not a narrator or a language robot. "
            "Use connected speech, natural rhythm, clear but unstressed function words and a brief natural pause where appropriate. "
            "Do not over-enunciate, add words, or read the instructions. Speak only the provided sentence."
        )
        spec = {"version": VERSION, "model": MODEL, "text": text, "voice": voice, "rate": rate, "instructions": instructions, "id": f"{slug}-{index}"}
        key = hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()
        result.append({**spec, "key": key, "locale": accent, "slug": slug, "index": index, "who": who, "topic": topic["title"], "character": character, "accent": ACCENTS[accent]})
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
    return {"provider": "gemini", "configured": configured(), "total": len(items), "ready": sum(s["ready"] for s in items), "items": items, "error": _error}


def synthesize(client: httpx.Client, spec: dict) -> bytes:
    """Use the existing Cloud TTS credential with Gemini's separate styling prompt."""
    key = get_settings().google_tts_api_key
    if not key:
        raise AppError("tts_not_configured", "GOOGLE_TTS_API_KEY is not set", 503)
    body = {
        "input": {"text": spec["text"], "prompt": spec["instructions"]},
        "voice": {"languageCode": spec["locale"], "name": spec["voice"], "modelName": MODEL},
        "audioConfig": {"audioEncoding": "MP3"},
    }
    try:
        response = client.post(ENDPOINT, json=body, headers={"X-Goog-Api-Key": key.get_secret_value()})
    except httpx.HTTPError:
        raise AppError("tts_failed", "Gemini TTS network error", 502) from None
    if response.status_code != 200:
        # Never log raw provider bodies; they can include credential/project information.
        hint = {400: "Check model and locale configuration.", 401: "Google authentication is required.",
                403: "Check Gemini/Vertex AI access and IAM permissions in Google Cloud.",
                429: "Check Google Cloud quota or rate limits."}.get(response.status_code, "")
        raise AppError("tts_failed", f"Gemini TTS returned {response.status_code}. {hint}".strip(), 502)
    try:
        audio = base64.b64decode(response.json()["audioContent"], validate=True)
    except (KeyError, ValueError, TypeError, binascii.Error):
        raise AppError("tts_failed", "Gemini TTS returned invalid audio", 502) from None
    if not audio or not (audio.startswith(b"ID3") or (len(audio) >= 2 and audio[0] == 0xFF and audio[1] & 0xE0 == 0xE0)):
        raise AppError("tts_failed", "Gemini TTS did not return MP3 audio", 502)
    return audio


def generate(db: Session, client: httpx.Client | None = None) -> dict:
    """Generate at most six preview clips; never overwrite or change student recordings."""
    global _error
    if not configured():
        _error = "GOOGLE_TTS_API_KEY is not set"
        return {"made": 0, "skipped": 0, "failed": len(PLAN)}
    _error = None
    made = skipped = failed = 0
    own = client is None
    client = client or httpx.Client(timeout=120)
    try:
        have = set(db.scalars(select(SpeechClip.key).where(SpeechClip.kind == KIND)).all())
        for s in samples():
            if s["key"] in have:
                skipped += 1
                continue
            try:
                audio = synthesize(client, s)
            except AppError as exc:
                _error = exc.message
                failed += 1
                log.warning("Practical English preview %s failed: %s", s["id"], _error)
                # Authentication, quota, or model failures would otherwise repeat six calls.
                if any(code in _error for code in ("returned 400", "returned 401", "returned 403", "returned 404", "returned 429")):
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


def start_once() -> None:
    """Claim a single deployment-initiated test; normal admin retries stay available."""
    from sqlalchemy.dialects.postgresql import insert
    from app.db.session import SessionLocal
    from app.models import AppSetting
    from app.services import tts

    if not configured():
        log.warning("Gemini preview autorun: Google TTS key not configured")
        return
    marker = "gemini_preview_autorun_v2"
    with SessionLocal() as db:
        claimed = db.execute(
            insert(AppSetting).values(
                key=marker, value={"value": "attempted"},
                description="One-time Gemini preview generation claim; prevents duplicate provider spend."
            ).on_conflict_do_nothing(index_elements=["key"]).returning(AppSetting.key)
        ).scalar_one_or_none()
        db.commit()
    if claimed:
        started = tts.run_in_background(SLUG, False)
        log.info("Gemini preview autorun scheduled: %s", started)
