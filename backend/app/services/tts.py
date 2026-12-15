"""Turn a listening script ("Speaker: text" lines) into an MP3 with Google Cloud Text-to-Speech.

The API key comes from the GOOGLE_TTS_API_KEY environment variable only and is sent in a header, never in a URL
or to the browser. Recordings are stored in the database and regenerated only when the script or voices change."""
import base64
import hashlib
import json
import logging
import re
import threading
from xml.sax.saxutils import escape

import httpx
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.errors import AppError, not_found
from app.models import IeltsAudio, IeltsTest

log = logging.getLogger(__name__)
ENDPOINT = "https://texttospeech.googleapis.com/v1/text:synthesize"
MAX_BYTES = 4000  # Google allows 5000 bytes of input per request; stay below it
PAUSE_MS = 700  # silence after each speaker turn
DEFAULT_VOICES = ["en-GB-Chirp3-HD-Aoede", "en-GB-Chirp3-HD-Charon", "en-GB-Chirp3-HD-Kore", "en-GB-Chirp3-HD-Puck", "en-GB-Chirp3-HD-Leda"]
SPEAKING_RATE = 0.95

_errors: dict[str, str] = {}  # slug -> last failure message (admin status)
_running = threading.Lock()


def parse_script(transcript: str) -> list[tuple[str, str]]:
    turns = []
    for raw in transcript.splitlines():
        raw = raw.strip()
        if not raw:
            continue
        head, sep, rest = raw.partition(":")
        if sep and 0 < len(head) <= 30 and re.fullmatch(r"[A-Za-z][A-Za-z .'-]*", head):
            turns.append((head.strip(), rest.strip()))
        else:
            turns.append(("", raw))
    return turns


def script_hash(part: dict) -> str:
    blob = json.dumps({"t": part.get("transcript", ""), "v": part.get("voices") or {}, "r": SPEAKING_RATE, "p": PAUSE_MS}, sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()


def voice_map(part: dict, turns: list[tuple[str, str]]) -> dict[str, str]:
    chosen = dict(part.get("voices") or {})
    free = [v for v in DEFAULT_VOICES if v not in chosen.values()] or DEFAULT_VOICES
    for sp, _ in turns:
        if sp not in chosen:
            chosen[sp] = free[len(chosen) % len(free)]
    return chosen


def _chunks(text: str) -> list[str]:
    if len(text.encode()) <= MAX_BYTES:
        return [text]
    out, cur = [], ""
    for sentence in re.split(r"(?<=[.!?])\s+", text):
        if cur and len((cur + " " + sentence).encode()) > MAX_BYTES:
            out.append(cur)
            cur = sentence
        else:
            cur = f"{cur} {sentence}".strip()
    if cur:
        out.append(cur)
    return out


def _synthesize(client: httpx.Client, key: str, voice: str, text: str, pause: bool) -> bytes:
    if "Chirp3-HD" in voice:  # the most natural voices; they take plain text (no SSML) and pause on their own between turns
        inp = {"text": text}
    else:
        gap = f'<break time="{PAUSE_MS}ms"/>' if pause else ""
        inp = {"ssml": f"<speak>{escape(text)}{gap}</speak>"}
    body = {"input": inp, "voice": {"languageCode": voice[:5], "name": voice},
            "audioConfig": {"audioEncoding": "MP3", "speakingRate": SPEAKING_RATE, "sampleRateHertz": 24000}}
    last: Exception | None = None
    for attempt in range(3):
        try:
            r = client.post(ENDPOINT, json=body, headers={"X-Goog-Api-Key": key})
            if r.status_code in (429, 500, 503) and attempt < 2:
                continue
            if r.status_code != 200:
                raise AppError("tts_failed", f"Google TTS returned {r.status_code}", 502, "Дуу үүсгэхэд алдаа гарлаа")
            return base64.b64decode(r.json()["audioContent"])
        except httpx.HTTPError as e:  # network hiccup: retry
            last = e
    raise AppError("tts_failed", f"Google TTS unreachable: {last}", 502, "Дуу үүсгэхэд алдаа гарлаа")


def synthesize_part(part: dict, key: str, client: httpx.Client) -> tuple[bytes, dict[str, str]]:
    turns = parse_script(part["transcript"])
    voices = voice_map(part, turns)
    audio = bytearray()
    for sp, text in turns:
        pieces = _chunks(text)
        for j, piece in enumerate(pieces):
            audio += _synthesize(client, key, voices[sp], piece, pause=j == len(pieces) - 1)
    return bytes(audio), voices


def configured() -> bool:
    return bool(get_settings().google_tts_api_key)


def generate_for_test(db: Session, test: IeltsTest, client: httpx.Client | None = None, force: bool = False) -> dict:
    """Create or refresh the recording of every part that has a script. Returns counts."""
    settings = get_settings()
    if not settings.google_tts_api_key:
        raise AppError("tts_not_configured", "GOOGLE_TTS_API_KEY is not set", 503, "GOOGLE_TTS_API_KEY тохируулаагүй байна")
    key = settings.google_tts_api_key.get_secret_value()
    own = client is None
    client = client or httpx.Client(timeout=60)
    made = skipped = 0
    try:
        for i, part in enumerate(test.content.get("parts", [])):
            if not part.get("transcript"):
                continue
            h = script_hash(part)
            row = db.scalar(select(IeltsAudio).where(IeltsAudio.test_id == test.id, IeltsAudio.part_index == i))
            if row and row.script_hash == h and not force:
                skipped += 1
                continue
            data, voices = synthesize_part(part, key, client)
            if row:
                row.script_hash, row.data, row.voices = h, data, voices
            else:
                db.add(IeltsAudio(test_id=test.id, part_index=i, script_hash=h, data=data, voices=voices))
            db.commit()
            made += 1
    finally:
        if own:
            client.close()
    return {"made": made, "skipped": skipped}


def generate(db: Session, slug: str | None, force: bool = False, client: httpx.Client | None = None) -> dict:
    q = select(IeltsTest).where(IeltsTest.skill == "listening")
    if slug:
        q = q.where(IeltsTest.slug == slug)
    totals = {"made": 0, "skipped": 0, "failed": 0}
    for t in db.scalars(q.order_by(IeltsTest.order_index)).all():
        try:
            r = generate_for_test(db, t, client, force)
            totals["made"] += r["made"]
            totals["skipped"] += r["skipped"]
            _errors.pop(t.slug, None)
        except AppError as e:
            db.rollback()
            totals["failed"] += 1
            _errors[t.slug] = e.message if hasattr(e, "message") else str(e)
            log.warning("tts failed for %s: %s", t.slug, e)
    return totals


def run_in_background(slug: str | None, force: bool) -> bool:
    """Start generation on a worker thread with its own DB session. False if one is already running."""
    from app.db.session import SessionLocal

    if not _running.acquire(blocking=False):
        return False

    def work() -> None:
        try:
            with SessionLocal() as db:
                generate(db, slug, force)
        finally:
            _running.release()

    threading.Thread(target=work, daemon=True).start()
    return True


def status(db: Session) -> dict:
    rows = []
    # Never load the MP3 bytes here (the admin page polls this): ask the database for hash and size only.
    have = {(r[0], r[1]): (r[2], r[3]) for r in db.execute(select(IeltsAudio.test_id, IeltsAudio.part_index, IeltsAudio.script_hash, func.length(IeltsAudio.data)))}
    for t in db.scalars(select(IeltsTest).where(IeltsTest.skill == "listening").order_by(IeltsTest.order_index)).all():
        parts = []
        for i, p in enumerate(t.content.get("parts", [])):
            if not p.get("transcript"):
                continue
            a = have.get((t.id, i))
            parts.append({"part": i, "chars": len(p["transcript"]), "state": "none" if not a else ("ready" if a[0] == script_hash(p) else "stale"),
                          "kb": (a[1] or 0) // 1024 if a else 0})
        if parts:
            rows.append({"slug": t.slug, "title": t.title, "parts": parts, "error": _errors.get(t.slug)})
    return {"configured": configured(), "running": _running.locked(), "tests": rows}


def get_audio(db: Session, slug: str, part: int) -> bytes:
    t = db.scalar(select(IeltsTest).where(IeltsTest.slug == slug, IeltsTest.is_published.is_(True)))
    if not t:
        raise not_found("Audio")
    a = db.scalar(select(IeltsAudio).where(IeltsAudio.test_id == t.id, IeltsAudio.part_index == part))
    if not a:
        raise not_found("Audio")
    return a.data
