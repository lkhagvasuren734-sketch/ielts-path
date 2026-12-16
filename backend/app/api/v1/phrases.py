"""Practical English: sentence cards for everyday situations."""
from fastapi import APIRouter, Response

from app.api.deps import DB, PremiumUser
from app.core.errors import not_found
from app.seed.phrases_data import TOPICS
from app.services import tts

router = APIRouter(prefix="/phrases", tags=["phrases"])


def _topic(t: dict, have: set[str] | None = None) -> dict:
    out = {"slug": t["slug"], "title": t["title"], "title_mn": t["title_mn"], "scene": t["scene"], "count": len(t["sentences"])}
    if have is not None:
        out["sentences"] = [{"en": en, "mn": mn, "voice": who, "audio": tts.phrase_key(en, who), "has_audio": tts.phrase_key(en, who) in have}
                            for en, mn, who in t["sentences"]]
    return out


@router.get("")
def topics(user: PremiumUser) -> dict:
    return {"topics": [_topic(t) for t in TOPICS]}


@router.get("/{slug}")
def topic(slug: str, user: PremiumUser, db: DB) -> dict:
    t = next((x for x in TOPICS if x["slug"] == slug), None)
    if t is None:
        raise not_found("Topic")
    return _topic(t, tts.phrase_keys_ready(db))


@router.get("/audio/{key}")
def audio(key: str, user: PremiumUser, db: DB) -> Response:
    if len(key) != 64 or any(c not in "0123456789abcdef" for c in key):
        raise not_found("Audio")
    return Response(content=tts.get_clip(db, key), media_type="audio/mpeg", headers={"Cache-Control": "private, max-age=86400"})
