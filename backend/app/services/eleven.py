"""ElevenLabs as a second text-to-speech provider.

The key comes from the ELEVENLABS_API_KEY environment variable only and goes in a header, never to the browser.
The rest of the audio code keeps choosing Google voice names (gender + accent); when ElevenLabs is the active provider
`translate()` prefers the admin's saved voices, with default English-accent voices as an empty-roster fallback."""
import hashlib
import logging
import re
import time

import httpx
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.errors import AppError
from app.services import audio_style, settings_store

log = logging.getLogger(__name__)

BASE = "https://api.elevenlabs.io"
MODEL = "eleven_multilingual_v2"
ROSTER_KEY = "eleven_roster"
ACCENTS = {"en-GB": "british", "en-US": "american", "en-AU": "australian", "en-IN": "indian"}
_CHILD = re.compile(r"\b(child|kid|boy|girl|young|teen|youth)\b", re.I)

_cache: dict = {"roster": [], "at": 0.0}


def configured() -> bool:
    return bool(get_settings().elevenlabs_api_key)


def active() -> bool:
    s = get_settings()
    return s.tts_provider.lower() == "elevenlabs" and bool(s.elevenlabs_api_key)


def provider_tag() -> str:
    return "el2" if active() else ""  # el2: voices cast by character age, gender and situation


def _headers() -> dict:
    return {"xi-api-key": get_settings().elevenlabs_api_key.get_secret_value()}


def _provider_error(r: httpx.Response) -> str:
    """Return the provider status code, never the raw response or API key."""
    try:
        detail = r.json().get("detail")
    except (ValueError, AttributeError):
        detail = None
    code = detail.get("status") if isinstance(detail, dict) else None
    # ElevenLabs' documented status identifiers are lowercase words with underscores.
    # Do not include free-text messages, headers, or credentials in logs or errors.
    if isinstance(code, str) and re.fullmatch(r"[a-z][a-z_]{1,63}", code):
        log.warning("ElevenLabs HTTP %s (%s)", r.status_code, code)
        return f"ElevenLabs returned {r.status_code} ({code})"
    log.warning("ElevenLabs HTTP %s (no safe provider status)", r.status_code)
    return f"ElevenLabs returned {r.status_code}"


def credits_left(client: httpx.Client) -> int:
    """Included credits left in this billing period; paid overage is never counted."""
    try:
        r = client.get(f"{BASE}/v1/user/subscription", headers=_headers())
    except httpx.HTTPError as e:
        raise AppError("eleven_failed", f"ElevenLabs unreachable: {e}", 502, "ElevenLabs-тай холбогдож чадсангүй")
    if r.status_code != 200:
        raise AppError("eleven_failed", f"Could not read the credits left. {_provider_error(r)}", 502, "ElevenLabs-ийн үлдэгдлийг уншиж чадсангүй")
    try:
        d = r.json()
        return max(0, int(d["character_limit"]) - int(d["character_count"]))
    except (ValueError, KeyError, TypeError):
        raise AppError("eleven_failed", "Could not read the credits left", 502, "ElevenLabs-ийн үлдэгдлийг уншиж чадсангүй")


def _accent(labels: dict) -> str:
    a = (labels.get("accent") or "").lower()
    for code, word in ACCENTS.items():
        if word in a or (code == "en-GB" and ("british" in a or "uk" == a)):
            return code
    if "us" == a:
        return "en-US"
    return ""


def _entry(v: dict) -> dict | None:
    labels = v.get("labels") or {}
    g = (labels.get("gender") or "").lower()
    if g not in ("male", "female"):
        return None
    age = (labels.get("age") or "").lower()
    text = f"{v.get('name', '')} {v.get('description', '')} {labels.get('descriptive', '')}"
    child = age in ("young", "child") and _CHILD.search(text) is not None or bool(_CHILD.search(labels.get("descriptive", "") or ""))
    a = age.replace("-", "_").replace(" ", "_")
    ages = {"young": "young", "child": "child", "middle_aged": "adult", "adult": "adult", "old": "senior", "senior": "senior"}
    return {"id": v["voice_id"], "name": v.get("name", ""), "g": "f" if g == "female" else "m", "accent": _accent(labels), "child": child,
            "age": "child" if child else ages.get(a, ""), "use": (labels.get("use_case") or labels.get("usecase") or "").lower()}


def list_voices(client: httpx.Client | None = None, *, voice_type: str = "saved") -> list[dict]:
    """List available voices of the requested provider voice type."""
    own = client is None
    client = client or httpx.Client(timeout=30)
    out: list[dict] = []
    token = None
    try:
        for _ in range(10):
            params = {"page_size": 100, "voice_type": voice_type}
            if token:
                params["next_page_token"] = token
            r = client.get(f"{BASE}/v2/voices", params=params, headers=_headers())
            if r.status_code != 200:
                raise AppError("eleven_failed", _provider_error(r), 502, "ElevenLabs-аас дууг авч чадсангүй")
            data = r.json()
            for v in data.get("voices", []):
                e = _entry(v)
                if e:
                    out.append(e)
            if not data.get("has_more"):
                break
            token = data.get("next_page_token")
    except httpx.HTTPError as e:
        raise AppError("eleven_failed", f"ElevenLabs unreachable: {e}", 502, "ElevenLabs-тай холбогдож чадсангүй")
    finally:
        if own:
            client.close()
    return out


def refresh_roster(db: Session, client: httpx.Client | None = None) -> list[dict]:
    roster = list_voices(client)
    if not roster:
        # New accounts may have no saved voices. Prefer built-in voices with known English accents.
        roster = [v for v in list_voices(client, voice_type="default") if v["accent"] in ACCENTS]
        log.info("ElevenLabs empty saved voice roster: found %s default English-accent voices", len(roster))
    settings_store.set_setting(db, ROSTER_KEY, roster, description="ElevenLabs voices used for audio")
    db.commit()
    _cache.update(roster=roster, at=time.time())
    return roster


def roster() -> list[dict]:
    if time.time() - _cache["at"] > 60:
        from app.db.session import SessionLocal
        with SessionLocal() as db:
            _cache.update(roster=settings_store.get_setting(db, ROSTER_KEY) or [], at=time.time())
    return _cache["roster"]


def roster_summary(items: list[dict] | None = None) -> dict:
    items = roster() if items is None else items
    return {"total": len(items), "female": sum(v["g"] == "f" for v in items), "male": sum(v["g"] == "m" for v in items),
            "child": sum(v["child"] for v in items), "voices": [{"name": v["name"], "g": v["g"], "accent": v["accent"], "child": v["child"]} for v in items]}


def _gender_of(google_voice: str) -> str:
    tail = google_voice.rsplit("-", 1)[-1]
    return "f" if tail in audio_style.FEMALE_NAMES else "m"


def translate(google_voice: str, items: list[dict] | None = None) -> str:
    """Google voice name -> ElevenLabs voice id (same gender, same accent when the roster has one; stable per name)."""
    items = roster() if items is None else items
    if not items:
        raise AppError("eleven_no_voices", "No ElevenLabs voices in the roster; press Refresh voices", 503, "ElevenLabs дуу хоосон байна")
    g = _gender_of(google_voice)
    accent = google_voice[:5]
    adults = [v for v in items if v["g"] == g and not v["child"]] or [v for v in items if v["g"] == g] or items
    same = [v for v in adults if v["accent"] == accent] or adults
    # voices of one gender within the accent: the Google name picks the index, so different characters get different voices
    names = audio_style.FEMALE_NAMES if g == "f" else audio_style.MALE_NAMES
    tail = google_voice.rsplit("-", 1)[-1]
    idx = names.index(tail) if tail in names else int(hashlib.sha256(google_voice.encode()).hexdigest(), 16)
    return same[idx % len(same)]["id"]


def translate_all(voices: dict[str, str], items: list[dict] | None = None) -> dict[str, str]:
    """Translate every speaker's Google voice, giving two speakers of one recording different voices whenever the roster allows it."""
    items = roster() if items is None else items
    out: dict[str, str] = {}
    for sp, name in voices.items():
        vid = translate(name, items)
        if vid in out.values():
            free = [v for v in items if v["g"] == _gender_of(name) and not v["child"] and v["id"] not in out.values()]
            free = [v for v in free if v["accent"] == name[:5]] or free
            vid = free[0]["id"] if free else vid
        out[sp] = vid
    return out


FORMAL_USES = ("informative", "narration", "news", "educational")
CASUAL_USES = ("conversational", "characters", "social")
_AGE_STEP = {"child": 0, "young": 1, "adult": 2, "senior": 3}


def _score(v: dict, accent: str, who: dict) -> int:
    pts = 0
    if v.get("accent") == accent:
        pts += 2
    if v.get("age"):
        pts += max(0, 3 - 2 * abs(_AGE_STEP.get(v["age"], 2) - _AGE_STEP[who["age"]]))  # same age band 3, next band 1, further 0
    use = v.get("use", "")
    if any(u in use for u in (FORMAL_USES if who["formal"] else CASUAL_USES)):
        pts += 2
    return pts


def cast(who: dict[str, dict], accents: dict[str, str], key: str, items: list[dict] | None = None) -> dict[str, str]:
    """Pick one ElevenLabs voice per character. who[speaker] = {"g": "f"|"m", "age": child|young|adult|senior, "formal": bool}.
    Same gender is required, age and situation are matched by score, and two characters never share a voice."""
    items = roster() if items is None else items
    if not items:
        raise AppError("eleven_no_voices", "No ElevenLabs voices in the roster; press Refresh voices", 503, "ElevenLabs дуу хоосон байна")
    taken: set[str] = set()
    out: dict[str, str] = {}
    for sp, w in who.items():
        pool = [v for v in items if v["g"] == w["g"]] or items
        kids = [v for v in pool if v["child"]]
        pool = (kids if w["age"] == "child" and kids else [v for v in pool if not v["child"]]) or pool
        free = [v for v in pool if v["id"] not in taken] or [v for v in items if v["id"] not in taken] or pool
        tie = lambda v: hashlib.sha256(f"{key}|{sp}|{v['id']}".encode()).hexdigest()
        best = min(free, key=lambda v: (-_score(v, accents.get(sp, ""), w), tie(v)))
        out[sp] = best["id"]
        taken.add(best["id"])
    return out


def child_voice(items: list[dict] | None = None) -> str | None:
    items = roster() if items is None else items
    kids = [v for v in items if v["child"]]
    return kids[0]["id"] if kids else None


def spoken_text(text: str, pause: bool, pause_ms: int | None = None) -> str:
    """The text sent to ElevenLabs. Every character of it is billed, the pause mark included."""
    return f"{text} <break time=\"{min(3000, pause_ms or 700) / 1000:.1f}s\" />" if pause else text


def synthesize(client: httpx.Client, voice_id: str, text: str, pause: bool, rate: float | None = None, pause_ms: int | None = None, *,
               output_format: str = "mp3_44100_128") -> bytes:
    speed = max(0.7, min(1.2, float(rate or 1.0)))
    body_text = spoken_text(text, pause, pause_ms)
    body = {"text": body_text, "model_id": MODEL, "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "speed": speed}}
    last: Exception | None = None
    for attempt in range(3):
        try:
            r = client.post(f"{BASE}/v1/text-to-speech/{voice_id}", params={"output_format": output_format}, json=body, headers=_headers())
            if r.status_code in (429, 500, 503) and attempt < 2:
                time.sleep(1 + attempt)
                continue
            if r.status_code != 200:
                raise AppError("tts_failed", f"TTS: {_provider_error(r)}", 502, "Дуу үүсгэхэд алдаа гарлаа")
            return r.content
        except httpx.HTTPError as e:
            last = e
    raise AppError("tts_failed", f"ElevenLabs unreachable: {last}", 502, "Дуу үүсгэхэд алдаа гарлаа")
