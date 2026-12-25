"""Protection and backup of the recordings, which exist only in the database.

Lock: while the `audio_lock` setting is on, database triggers (migration m7k1ok9j5010) refuse to change or delete a recording.
The checks here only give a clear message first, and stop a generator before it spends credits on audio it could not save.

Backup: one zip per group, streamed one recording at a time. manifest.json is written last and says where each recording belongs,
so app.jobs.audio_restore can put it back, also into a new database where the ids are different."""
import hashlib
import io
import json
import re
import uuid
import zipfile
from collections.abc import Iterator
from datetime import datetime, timezone

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.errors import AppError, not_found
from app.models import Assessment, Course, Exercise, ExerciseAudio, IeltsAudio, IeltsTest, Lesson, Module, SpeechClip
from app.models.enums import Track
from app.services import eleven, openai_tts, tts
from app.services.settings_store import get_setting, set_setting

LOCK_KEY = "audio_lock"
FORMAT = 1
LEVELS = ("A0", "A1", "A2", "B1", "B2", "C1", "C2")
GROUPS = ("ielts-tests", *(f"lessons-{x.lower()}" for x in LEVELS), "lessons-other", "practical-english", "level-test")


# --- lock ------------------------------------------------------------------------------------------
def locked(db: Session) -> bool:
    return get_setting(db, LOCK_KEY) is True


def set_lock(db: Session, on: bool, updated_by=None) -> None:
    set_setting(db, LOCK_KEY, on, updated_by, "Recordings cannot be replaced or deleted while this is on")


def require_unlocked(db: Session) -> None:
    if locked(db):
        raise AppError("audio_locked", "The recordings are locked. Unlock them on the admin audio page first.", 409,
                       "Дуу бичлэгүүд түгжээтэй байна. Эхлээд админы аудио хуудсаас түгжээг тайлна уу.")


def require_editable(db: Session, exercise_ids: list[uuid.UUID]) -> None:
    """Refuse an edit that would delete the recording of one of these exercises or leave it out of step with its script."""
    if exercise_ids and db.scalar(select(ExerciseAudio.id).where(ExerciseAudio.exercise_id.in_(exercise_ids)).limit(1)):
        require_unlocked(db)


# --- backup ----------------------------------------------------------------------------------------
def _provider() -> str:
    return openai_tts.provider_tag() if openai_tts.active() else eleven.provider_tag() if eleven.active() else "google"


def _index(db: Session) -> dict[str, list[tuple[type, uuid.UUID, int]]]:
    """group -> (model, row id, size). Every recording is in exactly one group; the MP3 bytes are not loaded."""
    out: dict[str, list] = {g: [] for g in GROUPS}
    for rid, size in db.execute(select(IeltsAudio.id, func.length(IeltsAudio.data)).join(IeltsTest)
                                .order_by(IeltsTest.slug, IeltsAudio.part_index)):
        out["ielts-tests"].append((IeltsAudio, rid, size))
    q = (select(ExerciseAudio.id, func.length(ExerciseAudio.data), Course.track, Course.cefr_level)
         .join(Exercise, Exercise.id == ExerciseAudio.exercise_id).outerjoin(Lesson, Lesson.id == Exercise.lesson_id)
         .outerjoin(Module, Module.id == Lesson.module_id).outerjoin(Course, Course.id == Module.course_id)
         .order_by(Module.order_index, Lesson.order_index, Exercise.order_index, ExerciseAudio.id))
    for rid, size, track, level in db.execute(q):
        out[f"lessons-{level.value.lower()}" if track == Track.general_english else "lessons-other"].append((ExerciseAudio, rid, size))
    for rid, size, kind in db.execute(select(SpeechClip.id, func.length(SpeechClip.data), SpeechClip.kind).order_by(SpeechClip.key)):
        out["level-test" if kind == "leveltest" else "practical-english"].append((SpeechClip, rid, size))
    return out


def status(db: Session) -> dict:
    return {"locked": locked(db), "database_bytes": db.scalar(select(func.pg_database_size(func.current_database()))),
            "groups": [{"group": g, "count": len(rows), "bytes": sum(r[2] for r in rows)} for g, rows in _index(db).items() if rows]}


def exercise_place(ex: Exercise) -> dict:
    """Where an exercise sits, by names that stay the same when a database is built again."""
    place = {"order": ex.order_index, "variant": ex.variant, "title": ex.title}
    if ex.lesson is not None:
        m = ex.lesson.module
        return {"course": m.course.slug, "module": m.slug, "lesson": ex.lesson.slug, **place}
    return {"assessment": ex.assessment.slug if ex.assessment is not None else None, **place}


def _describe(db: Session, row) -> tuple[str, dict]:
    """(folder and name of the file, manifest entry)."""
    base = {"id": str(row.id), "created_at": row.created_at.isoformat()}
    if isinstance(row, IeltsAudio):
        t = db.get(IeltsTest, row.test_id)
        parts = t.content.get("parts", [])
        part = parts[row.part_index] if row.part_index < len(parts) else {}
        return f"{t.slug}/part-{row.part_index + 1}", {
            **base, "type": "ielts", "test_id": str(t.id), "test": t.slug, "part_index": row.part_index,
            "script_hash": row.script_hash, "voices": row.voices, "transcript": part.get("transcript")}
    if isinstance(row, ExerciseAudio):
        ex = db.get(Exercise, row.exercise_id)
        place = exercise_place(ex)
        name = "/".join(str(place[k]) for k in ("course", "module", "lesson", "assessment") if place.get(k))
        return f"{name}/{ex.order_index + 1}", {
            **base, "type": "exercise", "exercise_id": str(ex.id), "place": place, "script_hash": row.script_hash,
            "voices": row.voices, "transcript": ex.audio_transcript, "current": row.script_hash == tts.script_hash(tts._lesson_part(ex))}
    return f"{row.kind}/{row.key[:16]}", {**base, "type": "clip", "key": row.key, "kind": row.kind}


class _Sink(io.RawIOBase):
    """Write-only target for ZipFile whose content is handed on in pieces."""

    def __init__(self) -> None:
        self.buf = bytearray()

    def writable(self) -> bool:
        return True

    def write(self, b) -> int:
        self.buf += b
        return len(b)

    def take(self) -> bytes:
        out = bytes(self.buf)
        self.buf.clear()
        return out


def stream_group(db: Session, group: str) -> Iterator[bytes]:
    """The zip of one group. A recording that cannot be read breaks the download, so an incomplete backup never looks finished."""
    if group not in GROUPS:
        raise not_found("Backup")
    rows = _index(db)[group]
    if not rows:
        raise not_found("Backup")
    return _stream(db, group, rows)


def _stream(db: Session, group: str, rows: list) -> Iterator[bytes]:
    sink, files, items = _Sink(), {}, []
    with zipfile.ZipFile(sink, "w", zipfile.ZIP_STORED) as z:
        for model, rid, _ in rows:
            row = db.get(model, rid)
            if row is None:
                raise RuntimeError(f"recording {rid} disappeared during the backup")
            sha = hashlib.sha256(row.data).hexdigest()
            name, entry = _describe(db, row)
            if sha not in files:  # single-part IELTS tests play the same recording as the full test: store it once
                files[sha] = f"audio/{re.sub(r'[^A-Za-z0-9/_.-]+', '_', name)}_{sha[:8]}.mp3"
                z.writestr(files[sha], row.data)
            items.append({**entry, "file": files[sha], "sha256": sha, "bytes": len(row.data)})
            db.rollback()  # no long transaction, and the MP3 of the previous step is let go
            db.expunge_all()
            yield sink.take()
        z.writestr("manifest.json", json.dumps({
            "format": FORMAT, "group": group, "created_at": datetime.now(timezone.utc).isoformat(), "provider": _provider(),
            "recordings": len(items), "files": len(files), "items": items}, ensure_ascii=False, indent=1))
    yield sink.take()


# --- restore ---------------------------------------------------------------------------------------
def read_backup(path) -> dict:
    """Check every file in a backup zip against its checksum and return the manifest."""
    with zipfile.ZipFile(path) as z:
        manifest = json.loads(z.read("manifest.json"))
        if manifest.get("format") != FORMAT:
            raise ValueError("This is not a backup made by this version")
        if manifest["recordings"] != len(manifest["items"]):
            raise ValueError("The list of recordings is incomplete")
        for name, sha in {(i["file"], i["sha256"]) for i in manifest["items"]}:
            if hashlib.sha256(z.read(name)).hexdigest() != sha:
                raise ValueError(f"{name} is damaged")
    return manifest


def _find_exercise(db: Session, item: dict, by_place: dict[str, list[Exercise]]) -> Exercise | None:
    ex = db.get(Exercise, uuid.UUID(item["exercise_id"]))
    if ex is None:
        if not by_place:
            for e in db.scalars(select(Exercise).where(Exercise.audio_transcript.is_not(None))):
                by_place.setdefault(json.dumps(exercise_place(e), sort_keys=True), []).append(e)
        same = [e for e in by_place.get(json.dumps(item["place"], sort_keys=True), []) if e.audio_transcript == item["transcript"]]
        ex = same[0] if len(same) == 1 else None
    return ex if ex is not None and ex.audio_transcript == item["transcript"] else None


def restore(db: Session, path, apply: bool = False) -> dict:
    """Put back the recordings that are missing. An existing recording is never replaced: it is counted as `same` or `different`.
    `no_place` lists recordings whose lesson or test is gone or now has another script."""
    manifest = read_backup(path)
    result: dict = {"restored": 0, "same": 0, "different": 0, "no_place": [], "provider": manifest["provider"], "provider_now": _provider()}
    by_place: dict[str, list[Exercise]] = {}
    with zipfile.ZipFile(path) as z:
        for item in manifest["items"]:
            values = {"created_at": datetime.fromisoformat(item["created_at"])}
            if item["type"] == "clip":
                model, where = SpeechClip, [SpeechClip.key == item["key"]]
                values |= {"key": item["key"], "kind": item["kind"]}
            elif item["type"] == "ielts":
                t = db.scalar(select(IeltsTest).where(IeltsTest.slug == item["test"]))
                parts = t.content.get("parts", []) if t else []
                i = item["part_index"]
                if i >= len(parts) or parts[i].get("transcript") != item["transcript"]:
                    result["no_place"].append(f"{item['test']} part {i + 1}")
                    continue
                model, where = IeltsAudio, [IeltsAudio.test_id == t.id, IeltsAudio.part_index == i]
                values |= {"test_id": t.id, "part_index": i, "script_hash": item["script_hash"], "voices": item["voices"]}
            else:
                ex = _find_exercise(db, item, by_place)
                if ex is None:
                    result["no_place"].append(item["file"])
                    continue
                model, where = ExerciseAudio, [ExerciseAudio.exercise_id == ex.id]
                # the hash of a lesson recording includes the exercise id: a recording that was up to date stays so under a new id
                moved = str(ex.id) != item["exercise_id"] and item["current"]
                values |= {"exercise_id": ex.id, "voices": item["voices"],
                           "script_hash": tts.script_hash(tts._lesson_part(ex)) if moved else item["script_hash"]}
            have = db.scalar(select(func.encode(func.sha256(model.data), "hex")).where(*where))
            if have is not None:
                result["same" if have == item["sha256"] else "different"] += 1
                continue
            result["restored"] += 1
            if apply:
                rid = uuid.UUID(item["id"])
                taken = db.scalar(select(model.id).where(model.id == rid)) is not None
                row = model(id=uuid.uuid4() if taken else rid, data=z.read(item["file"]), **values)
                db.add(row)
                db.flush()
                db.expunge(row)
    if apply:
        db.commit()
    return result
