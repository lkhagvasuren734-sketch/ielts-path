"""Practical English: sentence cards for everyday situations."""
from fastapi import APIRouter, Response

from app.api.deps import DB, CurrentUser
from app.core.errors import not_found
from app.seed.phrases_data import TOPICS
from app.core.errors import subscription_required
from app.services import tts
from app.services.access import get_access_state

FREE_TOPICS = 2  # the first two topics are open to everybody; the rest are for members

router = APIRouter(prefix="/phrases", tags=["phrases"])


def _topic(t: dict, have: set[str] | None = None) -> dict:
    out = {"slug": t["slug"], "title": t["title"], "title_mn": t["title_mn"], "scene": t["scene"], "count": len(t["sentences"])}
    if have is not None:
        out["sentences"] = [{"en": en, "mn": mn, "voice": who, "audio": tts.phrase_key(en, who), "has_audio": tts.phrase_key(en, who) in have}
                            for en, mn, who in t["sentences"]]
    return out


@router.get("")
def topics(user: CurrentUser, db: DB) -> dict:
    member = get_access_state(db, user).has_premium
    return {"topics": [{**_topic(t), "locked": not member and i >= FREE_TOPICS} for i, t in enumerate(TOPICS)]}


@router.get("/{slug}")
def topic(slug: str, user: CurrentUser, db: DB) -> dict:
    idx = next((i for i, x in enumerate(TOPICS) if x["slug"] == slug), None)
    if idx is None:
        raise not_found("Topic")
    t = TOPICS[idx]
    if idx >= FREE_TOPICS and not get_access_state(db, user).has_premium:
        raise subscription_required()
    return _topic(t, tts.phrase_keys_ready(db))


@router.get("/audio/{key}")
def audio(key: str, user: CurrentUser, db: DB) -> Response:
    if len(key) != 64 or any(c not in "0123456789abcdef" for c in key):
        raise not_found("Audio")
    return Response(content=tts.get_clip(db, key), media_type="audio/mpeg", headers={"Cache-Control": "private, max-age=86400"})
