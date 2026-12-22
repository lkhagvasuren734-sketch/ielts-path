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
from app.services import audio_style, casting, eleven, openai_tts
from app.models import Exercise, ExerciseAudio, IeltsAudio, IeltsTest, SpeechClip

log = logging.getLogger(__name__)
ENDPOINT = "https://texttospeech.googleapis.com/v1/text:synthesize"
MAX_BYTES = 4000  # Google allows 5000 bytes of input per request; stay below it
PAUSE_MS = 700  # silence after each speaker turn
DEFAULT_VOICES = ["en-GB-Chirp3-HD-Aoede", "en-GB-Chirp3-HD-Charon", "en-GB-Chirp3-HD-Kore", "en-GB-Chirp3-HD-Puck", "en-GB-Chirp3-HD-Leda"]
SPEAKING_RATE = 0.95

_errors: dict[str, str] = {}  # slug -> last failure message (admin status)
_running = threading.Lock()


_WORD = r"[A-Z][A-Za-z'-]*"
# "Teacher:", "Dr Ganbold:", "Shop assistant:" at the start of the text or right after the end of a sentence
_LABEL = re.compile(rf"(?:^|(?<=[.?!\"”’)]))\s*((?:(?:Dr|Mr|Mrs|Ms|Prof)\.? )?{_WORD}(?: (?:[a-z]+|{_WORD})){{0,2}}):\s+")
_ALIASES = {"A": "Speaker A", "B": "Speaker B"}


def parse_script(transcript: str) -> list[tuple[str, str]]:
    """Split "Speaker: text" turns. Turns may be on separate lines or run together in one paragraph."""
    text = re.sub(r"(?m)^\s*Recording \d+\.\s*", "", transcript).strip()
    marks = [m for m in _LABEL.finditer(text) if not casting.is_sentence_opener(m.group(1))]
    if not marks:
        return [("", " ".join(text.split()))] if text else []
    turns = []
    if marks[0].start() > 0 and text[:marks[0].start()].strip():
        turns.append(("", " ".join(text[:marks[0].start()].split())))
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        body = " ".join(text[m.end():end].split())
        if body:
            name = m.group(1).strip()
            turns.append((_ALIASES.get(name, name), body))
    same = casting.canonical_labels(list(dict.fromkeys(sp for sp, _ in turns)))
    return [(same[sp], body) for sp, body in turns]


FEMALE = {"teacher", "mum", "mother", "girl", "woman", "receptionist", "waitress", "ann", "anna", "tuya", "nara", "bolor", "oyunaa", "enkhjin",
          "sara", "mia", "ariuna", "michelle", "delgerma", "nomin", "gerel", "anu", "speaker b",
          "ella", "zoe", "lucy", "fiona", "isabel", "maya", "nina", "rachel", "alice", "laura", "olivia", "helen", "mary", "emma", "sophie", "kate", "emily", "grace", "chloe", "hannah", "julia", "rose", "priya", "carla", "mrs rose", "singer"}
MALE = {"boy", "man", "dad", "father", "tom", "bat", "bold", "ben", "ganaa", "gantulga", "temuujin", "temuulen", "dr ganbold", "hart", "james", "daniel", "peter", "ryan", "henry", "leo", "paul", "noah", "adam", "luke", "chris", "alex", "oliver", "jack", "sam", "mark", "tim", "dr white",
        "professor", "waiter", "martin", "dan", "mr clark", "mr hart", "mr grey", "dr hart", "speaker a"}
FEMALE_VOICES = ["en-GB-Chirp3-HD-Aoede", "en-GB-Chirp3-HD-Kore", "en-GB-Chirp3-HD-Leda", "en-GB-Chirp3-HD-Zephyr"]
MALE_VOICES = ["en-GB-Chirp3-HD-Charon", "en-GB-Chirp3-HD-Puck", "en-GB-Chirp3-HD-Orus", "en-GB-Chirp3-HD-Fenrir"]


def _gender(label: str) -> str | None:
    k = label.lower()
    if k in FEMALE:
        return "f"
    if k in MALE:
        return "m"
    return casting.gender(label)


def script_hash(part: dict, *, include_provider: bool = True) -> str:
    d = {"t": part.get("transcript", ""), "v": part.get("voices") or {}, "r": SPEAKING_RATE, "p": PAUSE_MS}
    if part.get("level"):  # lesson recordings follow the audio standards (speed, accent, pauses, spoken numbers): see audio_style
        d["style"] = [3, part["level"], audio_style.LEVEL_SPEED[part["level"]], audio_style.LEVEL_PAUSE_MS[part["level"]], part.get("key")]
    if part.get("level") and re.search(r"(?:^|[.?!\s])(?:Boy|Girl|Child): ", part.get("transcript", "")):
        d["young"] = 1  # boys and girls get young-sounding voices: recordings with them are regenerated once
    if part.get("parser"):
        d["parser"] = part["parser"]  # lesson recordings: bump when speaker splitting / voice choice changes
    if include_provider and (eleven.active() or openai_tts.active()):
        d["provider"] = eleven.provider_tag() if eleven.active() else openai_tts.provider_tag()
    blob = json.dumps(d, sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()


def compatible_google_audio(part: dict, saved_hash: str) -> bool:
    """An existing Google recording with the exact same script/style is still usable after switching to ElevenLabs.

    Keep it available when Google fallback is configured; explicit Regenerate still upgrades it.
    """
    return eleven.active() and configured_google() and saved_hash == script_hash(part, include_provider=False)


def ielts_openai_hash(part: dict) -> str:
    """Hash of an IELTS recording made with OpenAI voices. It does not depend on TTS_PROVIDER."""
    return hashlib.sha256(f"ielts-openai-1|{script_hash(part, include_provider=False)}".encode()).hexdigest()


def ielts_eleven_hash(part: dict) -> str:
    """Hash of an IELTS set recording made by the credit-limited ElevenLabs run."""
    return hashlib.sha256(f"ielts-eleven-1|{script_hash(part, include_provider=False)}".encode()).hexdigest()


def current_ielts_audio(part: dict, saved_hash: str) -> bool:
    """The saved IELTS recording matches the script: made by the active provider, by a set run, or a Google one that is still usable."""
    return saved_hash in (script_hash(part), ielts_openai_hash(part), ielts_eleven_hash(part)) or compatible_google_audio(part, saved_hash)


def voice_map(part: dict, turns: list[tuple[str, str]]) -> dict[str, str]:
    """Explicit voices first; the rest by gender of the label (teacher/mum/girl = female, boy/man/dad = male),
    unknown names get the opposite gender of the previous speaker so a dialogue never has two identical voices."""
    chosen = dict(part.get("voices") or {})
    used = set(chosen.values())
    last = None
    for sp, _ in turns:
        if sp in chosen:
            last = "f" if chosen[sp] in FEMALE_VOICES else "m" if chosen[sp] in MALE_VOICES else last
            continue
        g = _gender(sp) or (("m" if last == "f" else "f") if last else "f")
        pool = FEMALE_VOICES if g == "f" else MALE_VOICES
        free = [v for v in pool if v not in used] or pool
        chosen[sp] = free[0]
        used.add(free[0])
        last = g
    return chosen


def _chunks(text: str, limit: int = MAX_BYTES) -> list[str]:
    if len(text.encode()) <= limit:
        return [text]
    out, cur = [], ""
    for sentence in re.split(r"(?<=[.!?])\s+", text):
        if cur and len((cur + " " + sentence).encode()) > limit:
            out.append(cur)
            cur = sentence
        else:
            cur = f"{cur} {sentence}".strip()
    if cur:
        out.append(cur)
    return out


_extras_ok = {"ssml": True, "pron": True}  # Chirp 3 pauses (SSML) and custom pronunciations: switched off for the run if Google refuses them


def _synthesize(client: httpx.Client, key: str, voice: str, text: str, pause: bool, rate: float | None = None, pause_ms: int | None = None,
                pron: list[dict] | None = None, *, allow_google_fallback: bool = True) -> bytes:
    young = voice.endswith("#kid")  # a boy or a girl in a lesson recording
    voice = voice[:-4] if young else voice
    if openai_tts.active():
        kid = voice == "oa:child" or young
        return openai_tts.synthesize(client, PHRASE_CHILD_VOICE if kid else voice, text, rate, child=kid)
    if eleven.active():
        try:
            vid = voice[3:] if voice.startswith("el:") else (eleven.child_voice() if young else None) or eleven.translate(voice)
            return eleven.synthesize(client, vid, text, pause, rate, pause_ms)
        except AppError as e:
            if not allow_google_fallback or not configured_google():
                raise
            log.warning("ElevenLabs failed (%s); using Google for this piece", e.message)
            # "el:<id>" is a provider-specific child-voice ID, not a Google voice name.
            # The phrase key still uses the selected ID, so generated cards stay accessible.
            if voice.startswith("el:"):
                voice = PHRASE_CHILD_VOICE
    chirp = "Chirp3-HD" in voice
    ms = pause_ms or PAUSE_MS
    gap = f'<break time="{ms}ms"/>' if pause else ""
    if chirp and pause_ms is None:  # the most natural voices; the older path gives them plain text and they pause on their own
        inp = {"text": text}
    elif chirp and _extras_ok["ssml"]:
        inp = {"ssml": f"<speak>{escape(text)}{gap}</speak>"}
    elif chirp:
        inp = {"text": text}
    else:
        inp = {"ssml": f"<speak>{escape(text)}{gap}</speak>"}
    if pron and chirp and _extras_ok["pron"] and "text" in inp:
        inp["customPronunciations"] = {"pronunciations": pron}
    body = {"input": inp, "voice": {"languageCode": voice[:5], "name": voice},
            "audioConfig": {"audioEncoding": "MP3", "speakingRate": rate or SPEAKING_RATE, "sampleRateHertz": 24000}}
    last: Exception | None = None
    for attempt in range(3):
        try:
            r = client.post(ENDPOINT, json=body, headers={"X-Goog-Api-Key": key})
            if r.status_code == 400 and chirp and pause_ms is not None and (_extras_ok["ssml"] or _extras_ok["pron"] or "customPronunciations" in inp):
                # Google did not accept the pause markup or the custom pronunciation: drop it for the rest of this run and retry in plain form
                if "ssml" in inp:
                    _extras_ok["ssml"] = False
                else:
                    _extras_ok["pron"] = False
                return _synthesize(client, key, voice, text, pause, rate, pause_ms, pron if _extras_ok["pron"] else None)
            if r.status_code in (429, 500, 503) and attempt < 2:
                continue
            if r.status_code != 200:
                raise AppError("tts_failed", f"Google TTS returned {r.status_code}", 502, "Дуу үүсгэхэд алдаа гарлаа")
            return base64.b64decode(r.json()["audioContent"])
        except httpx.HTTPError as e:  # network hiccup: retry
            last = e
    raise AppError("tts_failed", f"Google TTS unreachable: {last}", 502, "Дуу үүсгэхэд алдаа гарлаа")


YOUNG_SPEAKERS = {"boy": "m", "girl": "f", "child": "m"}


def synthesize_part(part: dict, key: str, client: httpx.Client, *, allow_google_fallback: bool = True) -> tuple[bytes, dict[str, str]]:
    turns = parse_script(part["transcript"])
    if part.get("level"):  # lesson recording: level speed, accent, a voice per character, pauses and spoken numbers
        level = part["level"]
        speakers = list(dict.fromkeys(sp for sp, _ in turns))
        key = part.get("key") or part["transcript"][:40]
        explicit = dict(part.get("voices") or {})
        for sp in speakers:  # a boy or a girl must not sound like an adult: the youngest-sounding voice, marked "#kid" for the other providers
            if sp not in explicit and sp.strip().lower() in YOUNG_SPEAKERS:
                explicit[sp] = audio_style.young_voice(level, key, YOUNG_SPEAKERS[sp.strip().lower()]) + "#kid"
        voices = audio_style.plan_voices(speakers, {sp: _gender(sp) for sp in speakers}, level, key, explicit or None)
        if eleven.active():  # ElevenLabs: cast every character by gender, age and situation instead of translating the Google voice
            who = {sp: {"g": _gender(sp) or ("f" if voices[sp].rsplit("-", 1)[-1].split("#")[0] in audio_style.FEMALE_NAMES else "m"),
                        "age": "child" if voices[sp].endswith("#kid") else casting.age(sp), "formal": casting.formal(sp)} for sp in speakers}
            ids = eleven.cast(who, {sp: voices[sp][:5] for sp in speakers}, key)
            voices = {sp: "el:" + ids[sp] for sp in speakers}
        audio = bytearray()
        for sp, text in turns:
            spoken = audio_style.speakable(text)
            pron = audio_style.pronunciations_in(spoken)
            pieces = _chunks(spoken)
            for j, piece in enumerate(pieces):
                audio += _synthesize(client, key, voices[sp], piece, pause=j == len(pieces) - 1, rate=audio_style.LEVEL_SPEED[level],
                                     pause_ms=audio_style.LEVEL_PAUSE_MS[level], pron=pron, allow_google_fallback=allow_google_fallback)
        return bytes(audio), voices
    voices = voice_map(part, turns)
    audio = bytearray()
    for sp, text in turns:
        pieces = _chunks(text)
        for j, piece in enumerate(pieces):
            audio += _synthesize(client, key, voices[sp], piece, pause=j == len(pieces) - 1, allow_google_fallback=allow_google_fallback)
    return bytes(audio), voices


def configured_google() -> bool:
    return bool(get_settings().google_tts_api_key)


def configured() -> bool:
    return openai_tts.active() or eleven.active() or configured_google()


def _key() -> str:
    """The Google key, or a placeholder when ElevenLabs is the active provider (its key is read inside eleven.py)."""
    settings = get_settings()
    if eleven.active() or openai_tts.active():
        return settings.google_tts_api_key.get_secret_value() if settings.google_tts_api_key else "-"
    if not settings.google_tts_api_key:
        raise AppError("tts_not_configured", "GOOGLE_TTS_API_KEY is not set", 503, "GOOGLE_TTS_API_KEY тохируулаагүй байна")
    return settings.google_tts_api_key.get_secret_value()


def generate_for_test(db: Session, test: IeltsTest, client: httpx.Client | None = None, force: bool = False) -> dict:
    """Create or refresh the recording of every part that has a script. Returns counts."""
    settings = get_settings()
    key = _key()
    own = client is None
    client = client or httpx.Client(timeout=60)
    made = skipped = 0
    try:
        for i, part in enumerate(test.content.get("parts", [])):
            if not part.get("transcript"):
                continue
            h = script_hash(part)
            row = db.scalar(select(IeltsAudio).where(IeltsAudio.test_id == test.id, IeltsAudio.part_index == i))
            if row and not force and current_ielts_audio(part, row.script_hash):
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


IELTS_OPENAI_SLUG = "ielts-openai"  # pseudo-slug: replace the recordings of the IELTS sets with OpenAI ones, whatever TTS_PROVIDER is
OPENAI_CHUNK_BYTES = 1800  # the model reads long passages less reliably, so a talk is recorded in shorter pieces


def _ielts_set_tests(db: Session) -> list[IeltsTest]:
    """Listening tests that belong to a numbered set, in set order with the full test before its single-part copies."""
    rows = db.scalars(select(IeltsTest).where(IeltsTest.skill == "listening", IeltsTest.slug.like("set-%"))).all()
    return sorted(rows, key=lambda t: (t.content.get("set") or 0, "part_of" in t.content, t.slug))


def openai_voices(part: dict, turns: list[tuple[str, str]]) -> dict[str, tuple[str, str]]:
    """Speaker -> (OpenAI voice, accent locale). Gender and accent follow the voices planned for the script; nobody shares a voice."""
    planned = voice_map(part, turns)
    out: dict[str, tuple[str, str]] = {}
    for sp in dict.fromkeys(sp for sp, _ in turns):
        pool = openai_tts.IELTS_VOICES["f" if planned[sp].rsplit("-", 1)[-1] in audio_style.FEMALE_NAMES else "m"]
        used = [v for v, _ in out.values()]
        out[sp] = (next((v for v in pool if v not in used), pool[0]), planned[sp][:5])
    return out


def _ielts_turns(part: dict) -> list[tuple[str, str]]:
    turns = parse_script(part["transcript"])
    if len(turns) > 1 and not turns[0][0]:  # a talk without speaker labels: a "Word:" inside it is part of the talk
        turns = [("", " ".join(part["transcript"].split()))]
    return turns


def synthesize_ielts_openai(part: dict, client: httpx.Client) -> tuple[bytes, dict[str, str]]:
    turns = _ielts_turns(part)
    voices = openai_voices(part, turns)
    audio = bytearray()
    for sp, text in turns:
        voice, locale = voices[sp]
        for piece in _chunks(text, OPENAI_CHUNK_BYTES):
            clip = openai_tts.synthesize(client, "", piece, voice_override=voice,
                                         instructions_override=openai_tts.ielts_instructions(locale, talk=len(voices) == 1))
            audio += clip + openai_tts.silence_like(clip, 400)
    return bytes(audio), {sp: f"openai:{v}" for sp, (v, _) in voices.items()}


def generate_ielts_openai(db: Session, client: httpx.Client | None = None) -> dict:
    """Record the IELTS sets with OpenAI voices. Every script is paid for once: the single-part tests copy the full test's recording.

    The run stops at the first provider error (for example when the credits run out). Each old recording is replaced only
    once its new one is complete, so every test stays playable and a rerun continues where it stopped."""
    made = copied = skipped = failed = 0
    own = client is None
    client = client or httpx.Client(timeout=120)
    try:
        for test in _ielts_set_tests(db):
            for i, part in enumerate(test.content.get("parts", [])):
                if not part.get("transcript"):
                    continue
                h = ielts_openai_hash(part)
                row = db.scalar(select(IeltsAudio).where(IeltsAudio.test_id == test.id, IeltsAudio.part_index == i))
                if row and row.script_hash == h:
                    skipped += 1
                    continue
                same = db.scalar(select(IeltsAudio).where(IeltsAudio.script_hash == h).limit(1))
                if same:
                    data, voices = same.data, same.voices
                    copied += 1
                else:
                    data, voices = synthesize_ielts_openai(part, client)
                    made += 1
                if row:
                    row.script_hash, row.data, row.voices = h, data, voices
                else:
                    db.add(IeltsAudio(test_id=test.id, part_index=i, script_hash=h, data=data, voices=voices))
                db.commit()
                db.expire_all()  # do not keep the MP3s of the whole run in memory
        _errors.pop(IELTS_OPENAI_SLUG, None)
    except AppError as e:
        db.rollback()
        failed = 1
        _errors[IELTS_OPENAI_SLUG] = e.message
        log.warning("OpenAI recording of the IELTS sets stopped: %s", e.message)
    finally:
        if own:
            client.close()
    return {"made": made, "copied": copied, "skipped": skipped, "failed": failed}


IELTS_ELEVEN_SLUG = "ielts-eleven"  # pseudo-slug: record the IELTS sets with ElevenLabs, within the credits left
IELTS_ELEVEN_PAID_SLUG = "ielts-eleven-paid"  # the same, and the account's prepaid top-up may be used after the included credits


def _eleven_pieces(part: dict) -> list[tuple[str, str, bool]]:
    """(speaker, text, pause after it) for every request of one section."""
    out = []
    for sp, text in _ielts_turns(part):
        pieces = _chunks(text)
        out += [(sp, piece, j == len(pieces) - 1) for j, piece in enumerate(pieces)]
    return out


def ielts_eleven_cost(part: dict) -> int:
    """The most credits one section can cost: one per character sent (API rates can be lower)."""
    return sum(len(eleven.spoken_text(text, pause)) for _, text, pause in _eleven_pieces(part))


def synthesize_ielts_eleven(part: dict, client: httpx.Client) -> tuple[bytes, dict[str, str]]:
    planned = voice_map(part, _ielts_turns(part))
    pieces = _eleven_pieces(part)
    ids = eleven.translate_all({sp: planned[sp] for sp, _, _ in pieces})
    # 64 kbps is plenty for one voice at a time and halves what the database has to hold
    audio = b"".join(eleven.synthesize(client, ids[sp], text, pause, output_format="mp3_44100_64") for sp, text, pause in pieces)
    return audio, {sp: "el:" + vid for sp, vid in ids.items()}


def generate_ielts_eleven(db: Session, client: httpx.Client | None = None, *, paid: bool = False) -> dict:
    """Record the IELTS sets with ElevenLabs without going over the credits left in the billing period.

    `paid` skips that limit: ElevenLabs then draws on the prepaid top-up, and the run stops when it refuses a request.

    A set starts only when all its missing sections fit, so no set is left with mixed voices for lack of credits. Each script is
    paid for once (single-part tests copy it), nothing falls back to Google, and old recordings stay until the new one is complete."""
    result = {"made": 0, "copied": 0, "skipped": 0, "waiting": 0, "failed": 0}
    own = client is None
    client = client or httpx.Client(timeout=120)

    def saved(test, i):
        return db.scalar(select(IeltsAudio).where(IeltsAudio.test_id == test.id, IeltsAudio.part_index == i))

    try:
        if not eleven.configured():
            raise AppError("tts_not_configured", "ELEVENLABS_API_KEY is not set", 503, "ELEVENLABS_API_KEY тохируулаагүй байна")
        sets: dict[int, list[IeltsTest]] = {}
        for t in _ielts_set_tests(db):
            sets.setdefault(t.content.get("set") or 0, []).append(t)
        short = 0
        for tests in sets.values():
            jobs = [(t, i, p, ielts_eleven_hash(p)) for t in tests for i, p in enumerate(t.content.get("parts", [])) if p.get("transcript")]
            missing = {h: p for _, _, p, h in jobs if not db.scalar(select(IeltsAudio.id).where(IeltsAudio.script_hash == h).limit(1))}
            cost = sum(ielts_eleven_cost(p) for p in missing.values())
            if not paid and cost and cost > eleven.credits_left(client):
                result["waiting"] += 1
                short += cost
                continue
            for test, i, part, h in jobs:
                row = saved(test, i)
                if row and row.script_hash == h:
                    result["skipped"] += 1
                    continue
                same = db.scalar(select(IeltsAudio).where(IeltsAudio.script_hash == h).limit(1))
                data, voices = (same.data, same.voices) if same else synthesize_ielts_eleven(part, client)
                result["copied" if same else "made"] += 1
                if row:
                    row.script_hash, row.data, row.voices = h, data, voices
                else:
                    db.add(IeltsAudio(test_id=test.id, part_index=i, script_hash=h, data=data, voices=voices))
                db.commit()
                db.expire_all()  # do not keep the MP3s of the whole run in memory
        if short:
            left = eleven.credits_left(client)
            _errors[IELTS_ELEVEN_SLUG] = f"{result['waiting']} sets are waiting for credits: they need up to {short:,}, {left:,} left"
        else:
            _errors.pop(IELTS_ELEVEN_SLUG, None)
    except AppError as e:
        db.rollback()
        result["failed"] = 1
        _errors[IELTS_ELEVEN_SLUG] = e.message
        log.warning("ElevenLabs recording of the IELTS sets stopped: %s", e.message)
    finally:
        if own:
            client.close()
    return result


def speed_choice(course) -> bool:
    """Learners may pick 0.5x / 0.75x / 1x playback in general-English listening exercises from A0 to B1."""
    return course.track.value == "general_english" and course.cefr_level.value in ("A0", "A1", "A2", "B1")


LESSON_SLUG = "lessons"  # pseudo-slug: generate the lesson / level-test exercises instead of IELTS tests
BEGINNER_LESSONS_SLUG = "lessons-a0-a1"
BEGINNER_LEVELS = frozenset(("A0", "A1"))
INTERMEDIATE_LESSONS_SLUG = "lessons-a2-b1"
INTERMEDIATE_LEVELS = frozenset(("A2", "B1"))
UPPER_LEVELS_SLUG = "lessons-b2-c1"
UPPER_LEVELS = frozenset(("B2", "C1"))


def general_lesson_level(ex: Exercise) -> str | None:
    """Only actual general-English course lessons qualify for a level-scoped batch."""
    course = ex.lesson.module.course if ex.lesson is not None else None
    if course is None or course.track.value != "general_english":
        return None
    lvl = course.cefr_level.value
    return lvl if lvl in audio_style.LEVEL_SPEED else None


def exercise_level(ex: Exercise) -> str:
    try:
        course = ex.lesson.module.course if ex.lesson is not None else None
        lvl = course.cefr_level.value if course is not None and course.track.value == "general_english" else None
    except Exception:  # an exercise outside a general-English course (level test, IELTS): use the default
        lvl = None
    lvl = lvl or (ex.data or {}).get("level")
    return lvl if lvl in audio_style.LEVEL_SPEED else audio_style.DEFAULT_LEVEL


def _lesson_part(ex: Exercise) -> dict:
    return {"transcript": ex.audio_transcript or "", "voices": (ex.data or {}).get("voices") or {}, "parser": 2,
            "level": exercise_level(ex), "key": str(ex.id)}


def generate_for_lessons(db: Session, client: httpx.Client | None = None, force: bool = False, *, levels: frozenset[str] | None = None) -> dict:
    """Make missing script recordings, optionally only for lessons in specified general-English courses."""
    settings = get_settings()
    key = _key()
    own = client is None
    client = client or httpx.Client(timeout=60)
    made = skipped = failed = 0
    try:
        exs = db.scalars(select(Exercise).where(Exercise.audio_transcript.is_not(None), Exercise.audio_transcript != "",
                                                Exercise.audio_url.is_(None)).order_by(Exercise.created_at)).all()
        for ex in exs:
            if levels is not None and general_lesson_level(ex) not in levels:
                continue
            part = _lesson_part(ex)
            h = script_hash(part)
            row = db.scalar(select(ExerciseAudio).where(ExerciseAudio.exercise_id == ex.id))
            if row and row.script_hash == h and not force:
                skipped += 1
                continue
            try:
                data, voices = synthesize_part(part, key, client, allow_google_fallback=levels is None)
            except AppError as e:
                failed += 1
                _errors[LESSON_SLUG] = e.message if hasattr(e, "message") else str(e)
                log.warning("tts failed for exercise %s: %s", ex.id, e)
                continue
            if row:
                row.script_hash, row.data, row.voices = h, data, voices
            else:
                db.add(ExerciseAudio(exercise_id=ex.id, script_hash=h, data=data, voices=voices))
            db.commit()
            made += 1
        if not failed:
            _errors.pop(LESSON_SLUG, None)
    finally:
        if own:
            client.close()
    return {"made": made, "skipped": skipped, "failed": failed}


SAMPLES_SLUG = "samples"  # pseudo-slug: a few representative lesson recordings to listen to before generating all of them


def sample_exercises(db: Session) -> list[tuple[Exercise, str, str]]:
    """Representative listening exercises: for every level, the first recordings that cover its accents (up to three per level).
    Returns (exercise, level, accent locale)."""
    out: list[tuple[Exercise, str, str]] = []
    exs = db.scalars(select(Exercise).where(Exercise.audio_transcript.is_not(None), Exercise.audio_transcript != "", Exercise.audio_url.is_(None),
                                            Exercise.lesson_id.is_not(None)).order_by(Exercise.created_at)).all()
    by_level: dict[str, list[Exercise]] = {}
    for ex in exs:
        by_level.setdefault(exercise_level(ex), []).append(ex)
    for level in audio_style.LEVEL_SPEED:
        seen: set[str] = set()
        for ex in by_level.get(level, []):
            turns = parse_script(ex.audio_transcript)
            sp0 = turns[0][0] if turns else "Speaker A"
            accent = audio_style.plan_voices([sp0], {sp0: _gender(sp0)}, level, str(ex.id))[sp0][:5]
            if accent not in seen and len(seen) < 3:
                seen.add(accent)
                out.append((ex, level, accent))
    return out


def generate_samples(db: Session, client: httpx.Client | None = None) -> dict:
    """Make the sample recordings (forced), so the audio standards can be checked by ear before the whole library is generated."""
    settings = get_settings()
    key = _key()
    own = client is None
    client = client or httpx.Client(timeout=60)
    made = failed = 0
    try:
        for ex, level, accent in sample_exercises(db):
            part = _lesson_part(ex)
            try:
                data, voices = synthesize_part(part, key, client)
            except AppError as e:
                failed += 1
                _errors[SAMPLES_SLUG] = getattr(e, "message", str(e))
                continue
            row = db.scalar(select(ExerciseAudio).where(ExerciseAudio.exercise_id == ex.id))
            if row:
                row.script_hash, row.data, row.voices = script_hash(part), data, voices
            else:
                db.add(ExerciseAudio(exercise_id=ex.id, script_hash=script_hash(part), data=data, voices=voices))
            db.commit()
            made += 1
        if not failed:
            _errors.pop(SAMPLES_SLUG, None)
    finally:
        if own:
            client.close()
    return {"made": made, "failed": failed}


def samples_status(db: Session) -> list[dict]:
    have = {r[0]: r[1] for r in db.execute(select(ExerciseAudio.exercise_id, ExerciseAudio.script_hash))}
    rows = []
    for ex, level, accent in sample_exercises(db):
        h = have.get(ex.id)
        rows.append({"exercise_id": str(ex.id), "lesson_id": str(ex.lesson_id), "title": ex.title, "level": level, "accent": audio_style.ACCENT_NAME[accent],
                     "speed": audio_style.LEVEL_SPEED[level], "state": "none" if h is None else "ready" if h == script_hash(_lesson_part(ex)) else "stale"})
    return rows


def lesson_status(db: Session) -> dict:
    have = {r[0]: (r[1], r[2]) for r in db.execute(select(ExerciseAudio.exercise_id, ExerciseAudio.script_hash, func.length(ExerciseAudio.data)))}
    exs = db.scalars(select(Exercise).where(Exercise.audio_transcript.is_not(None), Exercise.audio_transcript != "",
                                            Exercise.audio_url.is_(None))).all()
    totals = {"total": 0, "ready": 0, "stale": 0, "none": 0, "chars": 0, "kb": 0}
    by_level = {level: dict(totals) for level in audio_style.LEVEL_SPEED}
    for ex in exs:
        a = have.get(ex.id)
        state = "none" if not a else "ready" if a[0] == script_hash(_lesson_part(ex)) else "stale"
        bucket = by_level.get(general_lesson_level(ex))
        for counts in (totals, bucket):
            if counts is None:
                continue
            counts["total"] += 1
            counts["chars"] += len(ex.audio_transcript)
            counts[state] += 1
            if state == "ready":
                counts["kb"] += (a[1] or 0) // 1024
    return {**totals, "by_level": by_level, "error": _errors.get(LESSON_SLUG)}


def get_exercise_audio(db: Session, exercise_id) -> bytes:
    a = db.scalar(select(ExerciseAudio).where(ExerciseAudio.exercise_id == exercise_id))
    if not a:
        raise not_found("Audio")
    return a.data


def exercise_ids_with_audio(db: Session, ids: list) -> set:
    """Ids (among `ids`) whose recording exists. Hash is not compared here: a stale file still beats the robot voice."""
    if not ids:
        return set()
    return set(db.scalars(select(ExerciseAudio.exercise_id).where(ExerciseAudio.exercise_id.in_(ids))).all())


PHRASE_SLUG = "phrases"  # pseudo-slug: the sentence cards of "Practical English"
PHRASE_VOICES = {"a": "en-GB-Chirp3-HD-Aoede", "b": "en-GB-Chirp3-HD-Charon"}  # visitor (female) / staff (male)


# The visitor ("a") is the same woman in every picture; the other speaker ("b") is whoever is in the picture, so the voice
# follows the picture's character: a woman's voice for a woman, a man's voice for a man. Voices vary between topics.
PHRASE_FEMALE_STAFF = ["en-GB-Chirp3-HD-Kore", "en-GB-Chirp3-HD-Leda", "en-GB-Chirp3-HD-Zephyr"]
PHRASE_CHILD_VOICE = "en-GB-Chirp3-HD-Puck"
PHRASE_MALE_STAFF = ["en-GB-Chirp3-HD-Charon", "en-GB-Chirp3-HD-Puck", "en-GB-Chirp3-HD-Orus", "en-GB-Chirp3-HD-Fenrir"]


def phrase_voice(slug: str, index: int, who: str) -> str:
    """Voice name for sentence `index` of topic `slug`; who is "a" (visitor) or "b" (the other person)."""
    if who != "b":
        if slug == "kids":  # the child in the pictures is a boy: a young-sounding male voice, never the mother's
            if eleven.active() and eleven.child_voice():
                return "el:" + eleven.child_voice()
            return "oa:child" if openai_tts.active() else PHRASE_CHILD_VOICE
        return PHRASE_VOICES["a"]
    from app.seed.phrases_scenes import SCENE_PLAN, staff_gender
    starts = [a for a, _ in (SCENE_PLAN.get(slug) or [(0, "")])]
    pic = max(k for k, a in enumerate(starts) if a <= index)
    pool = PHRASE_FEMALE_STAFF if staff_gender(slug, pic) == "f" else PHRASE_MALE_STAFF
    return pool[int(hashlib.sha256(slug.encode()).hexdigest(), 16) % len(pool)]


def phrase_key(text: str, voice: str) -> str:
    """`voice` is a voice name (or the old "a" / "b" codes)."""
    tag = f"|{eleven.provider_tag()}" if eleven.active() else f"|{openai_tts.provider_tag()}" if openai_tts.active() else ""
    return hashlib.sha256(f"phrase|{PHRASE_VOICES.get(voice, voice)}|{text}{tag}".encode()).hexdigest()


def _all_phrases() -> list[tuple[str, str]]:
    from app.seed.phrases_data import TOPICS
    return [(en, phrase_voice(t["slug"], i, who)) for t in TOPICS for i, (en, _mn, who) in enumerate(t["sentences"])]


def phrase_keys_ready(db: Session) -> set[str]:
    return set(db.scalars(select(SpeechClip.key).where(SpeechClip.kind == "phrase")).all())


def phrase_status(db: Session) -> dict:
    have = phrase_keys_ready(db)
    items = _all_phrases()
    ready = sum(1 for en, who in items if phrase_key(en, who) in have)
    from app.services import ai_voice_phrases
    return {"total": len(items), "ready": ready, "none": len(items) - ready, "error": _errors.get(PHRASE_SLUG), **ai_voice_phrases.counts(db)}


def generate_for_phrases(db: Session, client: httpx.Client | None = None, force: bool = False) -> dict:
    settings = get_settings()
    key = _key()
    own = client is None
    client = client or httpx.Client(timeout=60)
    made = skipped = failed = 0
    try:
        have = set() if force else phrase_keys_ready(db)
        for en, who in _all_phrases():  # `who` is a voice name here
            k = phrase_key(en, who)
            if k in have:
                skipped += 1
                continue
            try:
                data = _synthesize(client, key, PHRASE_VOICES.get(who, who), en, pause=False)
            except AppError as e:
                failed += 1
                _errors[PHRASE_SLUG] = str(e)
                continue
            row = db.scalar(select(SpeechClip).where(SpeechClip.key == k))
            if row:
                row.data = data
            else:
                db.add(SpeechClip(key=k, kind="phrase", data=data))
            db.commit()
            have.add(k)
            made += 1
        if not failed:
            _errors.pop(PHRASE_SLUG, None)
    finally:
        if own:
            client.close()
    return {"made": made, "skipped": skipped, "failed": failed}


LEVELTEST_SLUG = "leveltest"


def generate_for_leveltest(db: Session, client: httpx.Client | None = None, force: bool = False) -> dict:
    from app.services import level_test
    settings = get_settings()
    key = _key()
    own = client is None
    client = client or httpx.Client(timeout=60)
    made = skipped = failed = 0
    try:
        have = set(db.scalars(select(SpeechClip.key).where(SpeechClip.kind == "leveltest")).all())
        for k, script in level_test.level_scripts():
            if k in have and not force:
                skipped += 1
                continue
            try:
                data, _v = synthesize_part({"transcript": script, "voices": {}, "parser": 2}, key, client)
            except AppError as e:
                failed += 1
                _errors[LEVELTEST_SLUG] = str(e)
                continue
            row = db.scalar(select(SpeechClip).where(SpeechClip.key == k))
            if row:
                row.data = data
            else:
                db.add(SpeechClip(key=k, kind="leveltest", data=data))
            db.commit()
            made += 1
        if not failed:
            _errors.pop(LEVELTEST_SLUG, None)
    finally:
        if own:
            client.close()
    return {"made": made, "skipped": skipped, "failed": failed}


def get_clip(db: Session, key: str) -> bytes:
    c = db.scalar(select(SpeechClip).where(SpeechClip.key == key))
    if not c:
        raise not_found("Audio")
    return c.data


def run_in_background(slug: str | None, force: bool) -> bool:
    """Start generation on a worker thread with its own DB session. False if one is already running."""
    from app.db.session import SessionLocal
    from app.services import ai_voice_phrases

    if not _running.acquire(blocking=False):
        return False

    def work() -> None:
        try:
            with SessionLocal() as db:
                if slug == SAMPLES_SLUG:
                    generate_samples(db)
                elif slug == LESSON_SLUG:
                    generate_for_lessons(db, None, force)
                elif slug == BEGINNER_LESSONS_SLUG:
                    generate_for_lessons(db, None, force, levels=BEGINNER_LEVELS)
                elif slug == INTERMEDIATE_LESSONS_SLUG:
                    generate_for_lessons(db, None, force, levels=INTERMEDIATE_LEVELS)
                elif slug == UPPER_LEVELS_SLUG:
                    generate_for_lessons(db, None, force, levels=UPPER_LEVELS)
                elif slug == ai_voice_phrases.SLUG:
                    ai_voice_phrases.import_pending(db)
                elif slug == PHRASE_SLUG:
                    generate_for_phrases(db, None, force)
                elif slug == LEVELTEST_SLUG:
                    generate_for_leveltest(db, None, force)
                elif slug == IELTS_OPENAI_SLUG:
                    generate_ielts_openai(db)
                elif slug == IELTS_ELEVEN_SLUG:
                    generate_ielts_eleven(db)
                elif slug == IELTS_ELEVEN_PAID_SLUG:
                    generate_ielts_eleven(db, paid=True)
                else:
                    generate(db, slug, force)
        finally:
            _running.release()

    threading.Thread(target=work, daemon=True).start()
    return True


def status(db: Session) -> dict:
    from app.services import ai_voice_phrases

    rows = []
    openai = {"configured": openai_tts.configured(), "total": 0, "ready": 0}
    el = {"configured": eleven.configured(), "total": 0, "ready": 0}
    # Never load the MP3 bytes here (the admin page polls this): ask the database for hash and size only.
    have = {(r[0], r[1]): (r[2], r[3]) for r in db.execute(select(IeltsAudio.test_id, IeltsAudio.part_index, IeltsAudio.script_hash, func.length(IeltsAudio.data)))}
    for t in db.scalars(select(IeltsTest).where(IeltsTest.skill == "listening").order_by(IeltsTest.order_index)).all():
        parts = []
        for i, p in enumerate(t.content.get("parts", [])):
            if not p.get("transcript"):
                continue
            a = have.get((t.id, i))
            google_compatible = bool(a and compatible_google_audio(p, a[0]))
            if t.slug.startswith("set-"):
                openai["total"] += 1
                openai["ready"] += bool(a and a[0] == ielts_openai_hash(p))
                el["total"] += 1
                el["ready"] += bool(a and a[0] == ielts_eleven_hash(p))
            parts.append({"part": i, "chars": len(p["transcript"]),
                          "state": "none" if not a else ("ready" if current_ielts_audio(p, a[0]) else "stale"),
                          "google_compatible": google_compatible, "kb": (a[1] or 0) // 1024 if a else 0})
        if parts:
            rows.append({"slug": t.slug, "title": t.title, "parts": parts, "error": _errors.get(t.slug)})
    return {"configured": configured(), "running": _running.locked(), "tests": rows, "ielts_openai": {**openai, "error": _errors.get(IELTS_OPENAI_SLUG)}, "ielts_eleven": {**el, "error": _errors.get(IELTS_ELEVEN_SLUG)}, "lessons": lesson_status(db), "samples": samples_status(db), "phrases": phrase_status(db), "practical_previews": ai_voice_phrases.status(db), "leveltest": __import__("app.services.level_test", fromlist=["x"]).level_audio_status(db)}


def get_audio(db: Session, slug: str, part: int) -> bytes:
    t = db.scalar(select(IeltsTest).where(IeltsTest.slug == slug, IeltsTest.is_published.is_(True)))
    if not t:
        raise not_found("Audio")
    a = db.scalar(select(IeltsAudio).where(IeltsAudio.test_id == t.id, IeltsAudio.part_index == part))
    if not a:
        raise not_found("Audio")
    return a.data
