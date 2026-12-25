"""The audio lock and the backup: nothing changes a locked recording, and a backup puts lost recordings back."""
import io
import json
import zipfile

import pytest
from sqlalchemy import delete, func, select, text, update
from sqlalchemy.exc import DBAPIError

from app.core.errors import AppError
from app.models import AdminAuditLog, Exercise, ExerciseAudio, IeltsAudio, IeltsTest, SpeechClip, User
from app.models.enums import Role
from app.services import audio_vault, tts
from tests.conftest import auth_headers, register

ADMIN = "/api/v1/admin"


@pytest.fixture
def audio(seeded, db):
    """A few recordings of every kind. The lock is released at the end, or the next test could not empty the tables."""
    exs = db.scalars(select(Exercise).where(Exercise.audio_transcript.is_not(None), Exercise.audio_url.is_(None))
                     .order_by(Exercise.created_at, Exercise.id)).all()
    lessons = [e for e in exs if e.lesson_id][:3]
    placement = next(e for e in exs if e.assessment_id)
    for i, e in enumerate([*lessons, placement]):
        db.add(ExerciseAudio(exercise_id=e.id, script_hash=tts.script_hash(tts._lesson_part(e)), data=b"ID3 lesson %d" % i, voices={"A": "v"}))
    t = db.scalar(select(IeltsTest).where(IeltsTest.slug == "set-01-listening-part-1"))
    full = db.scalar(select(IeltsTest).where(IeltsTest.skill == "listening", IeltsTest.slug.like("set-01%"), IeltsTest.id != t.id))
    db.add_all([IeltsAudio(test_id=x.id, part_index=0, script_hash="h" * 64, data=b"ID3 shared section", voices={}) for x in (t, full)])
    db.add_all([SpeechClip(key="a" * 64, kind="phrase", data=b"ID3 phrase"), SpeechClip(key="b" * 64, kind="leveltest", data=b"ID3 level")])
    db.commit()
    yield lessons
    db.rollback()
    audio_vault.set_lock(db, False)
    db.commit()


def lock(db):
    audio_vault.set_lock(db, True)
    db.commit()


def admin(client, db):
    h = auth_headers(register(client, email="admin@example.com", name="Admin"))
    db.scalar(select(User).where(User.email == "admin@example.com")).role = Role.admin
    db.commit()
    return h


def snapshot(db):
    return {m.__name__: sorted((str(r.id), bytes(r.data), r.created_at, getattr(r, "script_hash", r.id), json.dumps(getattr(r, "voices", None)))
                               for r in db.scalars(select(m))) for m in (ExerciseAudio, IeltsAudio, SpeechClip)}


@pytest.mark.parametrize("statement", [
    update(ExerciseAudio).values(data=b"new"), delete(ExerciseAudio), update(IeltsAudio).values(voices={"x": "y"}), delete(IeltsAudio),
    update(SpeechClip).values(data=b"new"), delete(SpeechClip), text("TRUNCATE speech_clips"), text("TRUNCATE exercises CASCADE"),
    delete(IeltsTest), text("DELETE FROM courses")], ids=str)
def test_database_refuses_every_change_while_locked(audio, db, statement):
    lock(db)
    before = snapshot(db)
    with pytest.raises(DBAPIError, match="audio_locked"):
        db.execute(statement)
    db.rollback()
    assert snapshot(db) == before


def test_new_recordings_are_allowed_while_locked_and_changes_after_unlocking(audio, db):
    lock(db)
    db.add(SpeechClip(key="c" * 64, kind="phrase", data=b"ID3 new"))
    db.commit()
    audio_vault.set_lock(db, False)
    db.commit()
    assert db.execute(update(SpeechClip).values(data=b"changed")).rowcount == 3
    db.rollback()


def test_generators_are_refused_before_spending_credits(audio, client, db, monkeypatch):
    h = admin(client, db)
    lock(db)
    started = []
    monkeypatch.setattr(tts, "run_in_background", lambda *a: started.append(a) or True)
    for slug in (None, "lessons", "samples", "phrases", "leveltest", "ielts-openai", "ielts-eleven-paid", "set-01-listening-part-1"):
        r = client.post(f"{ADMIN}/ielts-audio/generate", json={"slug": slug, "force": True}, headers=h)
        assert r.status_code == 409 and r.json()["error"]["code"] == "audio_locked"
    assert not started


def test_admin_cannot_delete_or_rescript_a_recorded_lesson_while_locked(audio, client, db):
    h = admin(client, db)
    lock(db)
    ex = audio[0]
    url = f"{ADMIN}/content/exercises/{ex.id}"
    assert client.delete(url, headers=h).json()["error"]["code"] == "audio_locked"
    assert client.delete(f"{ADMIN}/content/lessons/{ex.lesson_id}", headers=h).json()["error"]["code"] == "audio_locked"
    assert client.patch(url, json={"audio_transcript": "A: Something else."}, headers=h).json()["error"]["code"] == "audio_locked"
    assert client.patch(url, json={"title": "New title", "audio_transcript": ex.audio_transcript}, headers=h).status_code < 300
    client.put(f"{ADMIN}/audio-vault/lock", json={"locked": False}, headers=h)
    assert client.delete(f"{ADMIN}/content/lessons/{ex.lesson_id}", headers=h).status_code == 204


def test_lock_switch_is_admin_only_and_audited(audio, client, db):
    student = auth_headers(register(client))
    for r in (client.get(f"{ADMIN}/audio-vault", headers=student), client.get(f"{ADMIN}/audio-vault/backup/ielts-tests", headers=student),
              client.put(f"{ADMIN}/audio-vault/lock", json={"locked": False}, headers=student)):
        assert r.status_code == 403
    h = admin(client, db)
    assert client.put(f"{ADMIN}/audio-vault/lock", json={"locked": True}, headers=h).json()["locked"] is True
    assert client.put(f"{ADMIN}/audio-vault/lock", json={"locked": False}, headers=h).json()["locked"] is False
    assert set(db.scalars(select(AdminAuditLog.action))) >= {"audio.lock", "audio.unlock"}


def download(client, db, tmp_path):
    h = admin(client, db)
    st = client.get(f"{ADMIN}/audio-vault", headers=h).json()
    paths = []
    for g in st["groups"]:
        r = client.get(f"{ADMIN}/audio-vault/backup/{g['group']}", headers=h)
        assert r.status_code == 200 and r.headers["content-type"] == "application/zip"
        p = tmp_path / f"{g['group']}.zip"
        p.write_bytes(r.content)
        assert audio_vault.read_backup(p)["recordings"] == g["count"]
        paths.append(p)
    assert sum(g["count"] for g in st["groups"]) == sum(db.scalar(select(func.count()).select_from(m)) for m in (ExerciseAudio, IeltsAudio, SpeechClip))
    return paths


def test_backup_restores_every_lost_recording_exactly(audio, client, db, tmp_path):
    before = snapshot(db)
    paths = download(client, db, tmp_path)
    ielts = audio_vault.read_backup(tmp_path / "ielts-tests.zip")
    assert ielts["recordings"] == 2 and ielts["files"] == 1  # the shared section is stored once
    for m in (ExerciseAudio, IeltsAudio, SpeechClip):
        db.execute(delete(m))
    db.commit()
    lock(db)  # restoring works with the lock on
    assert sum(audio_vault.restore(db, p)["restored"] for p in paths) == 8
    assert db.scalar(select(func.count()).select_from(SpeechClip)) == 0  # without apply nothing is written
    assert sum(audio_vault.restore(db, p, apply=True)["restored"] for p in paths) == 8
    db.expire_all()
    assert snapshot(db) == before
    again = [audio_vault.restore(db, p, apply=True) for p in paths]
    assert sum(r["same"] for r in again) == 8 and not any(r["restored"] or r["different"] or r["no_place"] for r in again)


def test_restore_keeps_existing_and_skips_changed_scripts(audio, client, db, tmp_path):
    download(client, db, tmp_path)
    first, second = audio[0], audio[1]
    db.execute(update(ExerciseAudio).where(ExerciseAudio.exercise_id == first.id).values(data=b"ID3 newer"))
    db.execute(delete(ExerciseAudio).where(ExerciseAudio.exercise_id == second.id))
    db.execute(update(Exercise).where(Exercise.id == second.id).values(audio_transcript="A: Another script."))
    db.commit()
    db.expire_all()
    results = [audio_vault.restore(db, p, apply=True) for p in tmp_path.glob("lessons-*.zip")]
    assert sum(r["different"] for r in results) == 1 and sum(len(r["no_place"]) for r in results) == 1
    assert db.scalar(select(ExerciseAudio.data).where(ExerciseAudio.exercise_id == first.id)) == b"ID3 newer"


def test_restore_into_a_rebuilt_database_with_new_ids(audio, client, db, tmp_path):
    paths = download(client, db, tmp_path)
    scripts = {r[1]: r[0] for r in db.execute(select(ExerciseAudio.data, Exercise.audio_transcript).join(Exercise))}
    old = set(db.scalars(select(Exercise.id)))
    db.execute(text("TRUNCATE courses, assessments, ielts_tests, exercise_audio, ielts_audio, speech_clips CASCADE"))
    db.commit()
    db.expire_all()
    from app.seed import run as seed_run
    seed_run.seed_general(db)
    db.flush()
    seed_run.seed_levels(db)
    seed_run.seed_ielts(db)
    seed_run.seed_placement(db)
    seed_run.seed_ielts_tests(db)
    db.commit()
    assert not old & set(db.scalars(select(Exercise.id)))
    results = [audio_vault.restore(db, p, apply=True) for p in paths]
    assert sum(r["restored"] for r in results) == 8 and not any(r["no_place"] for r in results)
    assert {r[1]: r[0] for r in db.execute(select(ExerciseAudio.data, Exercise.audio_transcript).join(Exercise))} == scripts
    assert tts.lesson_status(db)["stale"] == 0  # not listed as out of date, so nobody pays to record them again


def test_damaged_backup_is_refused(audio, client, db, tmp_path):
    download(client, db, tmp_path)
    src = tmp_path / "practical-english.zip"
    out = io.BytesIO()
    with zipfile.ZipFile(src) as a, zipfile.ZipFile(out, "w") as b:
        for n in a.namelist():
            b.writestr(n, b"ID3 damaged" if n.endswith(".mp3") else a.read(n))
    src.write_bytes(out.getvalue())
    with pytest.raises(ValueError, match="damaged"):
        audio_vault.restore(db, src, apply=True)


def test_unknown_group_is_not_found(db):
    with pytest.raises(AppError):
        audio_vault.stream_group(db, "users")
