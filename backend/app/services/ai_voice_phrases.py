"""Import generated Practical English card audio without overwriting existing voices."""
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import hashlib
import json
import logging
from pathlib import Path
import re
import uuid

import httpx
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.core.errors import AppError, not_found
from app.models import SpeechClip
from app.seed.phrases_data import TOPICS

log = logging.getLogger(__name__)
KIND = "phrase-ai-voice"
SLUG = "practical-previews"  # legacy admin route, now imports prepared recordings
MANIFEST = Path(__file__).resolve().parents[1] / "seed" / "practical_ai_voice_manifest.json"
URL = re.compile(r"^https://storage\.googleapis\.com/adm--audio-playback--7d--public/mcp-preview/[0-9a-f-]{36}\.mp3$")
STYLES = {"normal", "clear", "fancy", "deep", "crisp", "delicate"}
MAX_BYTES = 1024 * 1024
_error: str | None = None
PREVIEWS = (("shop", 0, "Customer"), ("shop", 1, "Shop assistant"),
            ("work", 0, "Colleague"), ("work", 1, "New colleague"),
            ("restaurant", 0, "Guest"), ("restaurant", 1, "Waiter"))


@lru_cache(maxsize=1)
def entries() -> dict[tuple[str, int], dict]:
    """Verify every entry against the current curriculum before it can be imported/served."""
    topics = {t["slug"]: t for t in TOPICS}
    result = {}
    for s in json.loads(MANIFEST.read_text(encoding="utf-8")):
        slug, index = s["slug"], s["index"]
        topic = topics.get(slug)
        if (topic is None or not isinstance(index, int) or not 0 <= index < len(topic["sentences"])
                or topic["sentences"][index][0] != s["text"] or s["style"] not in STYLES
                or not URL.fullmatch(s["url"]) or not re.fullmatch(r"[0-9a-f]{64}", s["sha256"])):
            log.warning("Skipped invalid AI voice manifest entry")
            continue
        key = hashlib.sha256(json.dumps(["ai-voice-generator-v1", slug, index, s["text"],
                                        s["style"], s["sha256"]], ensure_ascii=False).encode()).hexdigest()
        result[(slug, index)] = dict(s, key=key)
    return result


def configured() -> bool:
    return bool(entries())


def ready_keys(db: Session) -> set[str]:
    return set(db.scalars(select(SpeechClip.key).where(SpeechClip.kind == KIND)).all())


def preferred_key(slug: str, index: int, text: str, have: set[str]) -> str | None:
    s = entries().get((slug, index))
    return s["key"] if s and s["text"] == text and s["key"] in have else None


def counts(db: Session) -> dict:
    have = ready_keys(db)
    rows = entries()
    return {"ai_ready": sum(s["key"] in have for s in rows.values()),
            "ai_generated": len(rows), "ai_error": _error}


def download(client: httpx.Client, spec: dict) -> bytes:
    """Only accept exact allowlisted HTTPS audio URLs, verified against the downloaded SHA-256."""
    if not URL.fullmatch(spec["url"]):
        raise ValueError("Invalid audio host or URL")
    with client.stream("GET", spec["url"], follow_redirects=False) as response:
        if response.status_code != 200:
            raise ValueError(f"Audio download returned {response.status_code}")
        data = bytearray()
        for chunk in response.iter_bytes():
            data.extend(chunk)
            if len(data) > MAX_BYTES:
                raise ValueError("Audio exceeds size limit")
    audio = bytes(data)
    if not (audio.startswith(b"ID3") or (len(audio) >= 2 and audio[0] == 0xFF and audio[1] & 0xE0 == 0xE0)):
        raise ValueError("Audio was not MP3")
    if hashlib.sha256(audio).hexdigest() != spec["sha256"]:
        raise ValueError("Audio checksum mismatch")
    return audio


def import_pending(db: Session) -> dict:
    """Download verified files and commit distinct keys. A failed import leaves the old clip selected."""
    global _error
    _error = None
    have = ready_keys(db)
    pending = [s for s in entries().values() if s["key"] not in have]
    made = failed = 0
    # Bounded parallel downloads, but commit DB writes on the owning thread.
    with httpx.Client(timeout=httpx.Timeout(40.0, connect=10.0)) as client:
        def fetch(spec):
            try:
                return spec, download(client, spec), None
            except (httpx.HTTPError, ValueError) as exc:
                return spec, None, type(exc).__name__
        with ThreadPoolExecutor(max_workers=8) as pool:
            for spec, audio, error in pool.map(fetch, pending):
                if error:
                    failed += 1
                    log.warning("AI voice import failed for %s:%s (%s)", spec["slug"], spec["index"], error)
                    continue
                # Safe across restarts and multiple Render instances.
                stmt = insert(SpeechClip).values(id=uuid.uuid4(), key=spec["key"], kind=KIND,
                                                 data=audio).on_conflict_do_nothing(index_elements=["key"])
                made += int(db.execute(stmt).rowcount or 0)
                db.commit()
    if failed:
        _error = f"{failed} prepared audio files could not be imported. Existing recordings are still available."
    result = {"made": made, "skipped": len(entries()) - len(pending), "failed": failed}
    log.info("AI Voice Generator import completed: %s", result)
    return result


def status(db: Session) -> dict:
    from app.services import tts
    have, old = ready_keys(db), tts.phrase_keys_ready(db)
    topics = {t["slug"]: t for t in TOPICS}
    items = []
    for slug, index, role in PREVIEWS:
        s = entries().get((slug, index))
        if not s:
            continue
        topic = topics[slug]
        text, _, who = topic["sentences"][index]
        original_key = tts.phrase_key(text, tts.phrase_voice(slug, index, who))
        items.append({"id": f"{slug}-{index}", "topic": topic["title"], "character": role,
                      "text": text, "voice": s["style"], "ready": s["key"] in have,
                      "original_key": original_key if original_key in old else None})
    return {"provider": "ai-voice-generator", "configured": configured(), "total": len(items),
            "ready": sum(item["ready"] for item in items), "items": items, "error": _error}


def get_audio(db: Session, sample_id: str) -> bytes:
    item = next((entries().get((s, i)) for s, i, _ in PREVIEWS if sample_id == f"{s}-{i}"), None)
    if not item:
        raise not_found("Preview")
    clip = db.scalar(select(SpeechClip).where(SpeechClip.key == item["key"], SpeechClip.kind == KIND))
    if not clip:
        raise not_found("Preview audio")
    return clip.data
