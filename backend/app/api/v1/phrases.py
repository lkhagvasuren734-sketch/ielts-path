"""Practical English: sentence cards for everyday situations."""
from fastapi import APIRouter, Response

from app.api.deps import DB, CurrentUser
from app.core.errors import not_found
from app.seed.phrases_data import TOPICS
from app.seed.phrases_scenes import SCENE_PLAN
from app.core.errors import subscription_required
from app.services import ai_voice_phrases, tts
from app.services.access import get_access_state
from app.api.english_only import EnglishOnlyRoute

FREE_TOPICS = {"shop", "airport"}  # open to everybody (At the mall, At the airport); the rest are for members

router = APIRouter(route_class=EnglishOnlyRoute, prefix="/phrases", tags=["phrases"])


def _topic(t: dict, have: set[str] | None = None, ai_have: set[str] | None = None) -> dict:
    out = {"slug": t["slug"], "title": t["title"], "title_mn": t["title_mn"], "scene": t["scene"], "count": len(t["sentences"])}
    if have is not None:
        plan = SCENE_PLAN.get(t["slug"]) or [(0, "")]
        starts = [a for a, _ in plan]

        def pic(i: int) -> int:  # which picture goes with sentence i
            return max(k for k, a in enumerate(starts) if a <= i)

        out["pictures"] = len(plan)
        out["sentences"] = []
        for i, (en, mn, who) in enumerate(t["sentences"]):
            original = tts.phrase_key(en, tts.phrase_voice(t["slug"], i, who))
            new = ai_voice_phrases.preferred_key(t["slug"], i, en, ai_have or set())
            # Use the preferred original recording; retain the alternative only if the original is missing.
            selected = original if original in have else (new or original)
            out["sentences"].append({"en": en, "mn": mn, "voice": who,
                                     "audio": selected, "has_audio": bool(original in have or new),
                                     "pic": pic(i)})
    return out


@router.get("")
def topics(user: CurrentUser, db: DB) -> dict:
    member = get_access_state(db, user).has_premium
    return {"topics": [{**_topic(t), "locked": not member and t["slug"] not in FREE_TOPICS} for t in TOPICS]}


@router.get("/{slug}")
def topic(slug: str, user: CurrentUser, db: DB) -> dict:
    idx = next((i for i, x in enumerate(TOPICS) if x["slug"] == slug), None)
    if idx is None:
        raise not_found("Topic")
    t = TOPICS[idx]
    if slug not in FREE_TOPICS and not get_access_state(db, user).has_premium:
        raise subscription_required()
    return _topic(t, tts.phrase_keys_ready(db), ai_voice_phrases.ready_keys(db))


@router.get("/audio/{key}")
def audio(key: str, user: CurrentUser, db: DB) -> Response:
    if len(key) != 64 or any(c not in "0123456789abcdef" for c in key):
        raise not_found("Audio")
    return Response(content=tts.get_clip(db, key), media_type="audio/mpeg", headers={"Cache-Control": "private, max-age=86400"})
