"""Flashcard pictures for beginner vocabulary, generated with the OpenAI Images API (key: OPENAI_API_KEY, Render env only).

Pictures are stored in `speech_clips` (kind "word_image", compact WebP) under a hash of the word and its meaning, so a changed
definition simply makes a new picture. Only concrete nouns of A0-A2 get one. Generation is started by an admin, a limited batch
at a time, so the cost stays under control."""
import base64
import hashlib
import logging
import threading

import httpx
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.errors import AppError, not_found
from app.models import SpeechClip, Vocabulary
from app.models.enums import CEFRLevel

log = logging.getLogger(__name__)
URL = "https://api.openai.com/v1/images/generations"
MODEL = "gpt-image-1"
LEVELS = [CEFRLevel.A0, CEFRLevel.A1, CEFRLevel.A2]
KIND = "word_image"
_running = threading.Lock()
_errors: dict[str, str] = {}


def configured() -> bool:
    return bool(get_settings().openai_api_key)


def image_key(v: Vocabulary) -> str:
    return hashlib.sha256(f"wordimg|v1|{v.word}|{v.part_of_speech}|{v.definition_en}".encode()).hexdigest()


def candidates(db: Session) -> list[Vocabulary]:
    return list(db.scalars(select(Vocabulary).where(Vocabulary.part_of_speech == "noun", Vocabulary.cefr_level.in_(LEVELS))
                           .order_by(Vocabulary.cefr_level, Vocabulary.topic.nulls_first(), Vocabulary.word)))


def ready_keys(db: Session, keys: list[str]) -> set[str]:
    if not keys:
        return set()
    return set(db.scalars(select(SpeechClip.key).where(SpeechClip.kind == KIND, SpeechClip.key.in_(keys))))


def with_images(db: Session, words: list[Vocabulary]) -> dict:
    """{vocabulary id: True} for the words that have a picture (one query)."""
    keys = {image_key(v): v.id for v in words if v.part_of_speech == "noun" and v.cefr_level in LEVELS}
    return {keys[k]: True for k in ready_keys(db, list(keys))}


def prompt_for(v: Vocabulary) -> str:
    return (f"A simple, friendly, realistic-style illustration for an English-learning flashcard showing: {v.word} ({v.definition_en}). "
            "One clear subject centred on a plain light background, soft colours, no text, no letters, no logos, no people's faces in close-up.")


def make_image(client: httpx.Client, v: Vocabulary) -> bytes:
    s = get_settings()
    body = {"model": MODEL, "prompt": prompt_for(v), "size": "1024x1024", "quality": "low", "output_format": "webp", "output_compression": 70, "n": 1}
    try:
        r = client.post(URL, json=body, headers={"Authorization": f"Bearer {s.openai_api_key.get_secret_value()}"})
    except httpx.HTTPError as e:
        raise AppError("image_failed", f"OpenAI images unreachable: {e}", 502, "Зураг үүсгэхэд алдаа гарлаа")
    if r.status_code != 200:
        raise AppError("image_failed", f"OpenAI images returned {r.status_code}", 502, "Зураг үүсгэхэд алдаа гарлаа")
    return base64.b64decode(r.json()["data"][0]["b64_json"])


def generate(db: Session, limit: int, client: httpx.Client | None = None) -> dict:
    if not configured():
        raise AppError("image_not_configured", "OPENAI_API_KEY is not set", 503, "OPENAI_API_KEY тохируулаагүй байна")
    own = client is None
    client = client or httpx.Client(timeout=180)
    made = failed = 0
    try:
        words = candidates(db)
        have = ready_keys(db, [image_key(v) for v in words])
        for v in words:
            if made + failed >= limit:
                break
            k = image_key(v)
            if k in have:
                continue
            try:
                data = make_image(client, v)
            except AppError as e:
                failed += 1
                _errors["images"] = str(e)
                if failed >= 3:  # something systemic (bad key, no credit): stop instead of burning requests
                    break
                continue
            db.add(SpeechClip(key=k, kind=KIND, data=data))
            db.commit()
            made += 1
        if not failed:
            _errors.pop("images", None)
    finally:
        if own:
            client.close()
    return {"made": made, "failed": failed}


def status(db: Session) -> dict:
    words = candidates(db)
    have = ready_keys(db, [image_key(v) for v in words])
    return {"configured": configured(), "running": _running.locked(), "total": len(words), "ready": len(have), "error": _errors.get("images")}


def run_in_background(limit: int) -> bool:
    from app.db.session import SessionLocal

    if not _running.acquire(blocking=False):
        return False

    def work() -> None:
        try:
            with SessionLocal() as db:
                generate(db, limit)
        finally:
            _running.release()

    threading.Thread(target=work, daemon=True).start()
    return True


def get_image(db: Session, vocabulary_id) -> bytes:
    v = db.get(Vocabulary, vocabulary_id)
    row = db.scalar(select(SpeechClip).where(SpeechClip.key == image_key(v), SpeechClip.kind == KIND)) if v else None
    if row is None:
        raise not_found("Picture")
    return row.data
