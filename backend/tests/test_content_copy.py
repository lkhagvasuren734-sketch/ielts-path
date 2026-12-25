"""The lesson copy: complete, without student data or recordings, for admins only, and it changes nothing."""
import gzip
import json

from sqlalchemy import func, select

from app.models import Exercise, ExerciseAudio, LessonContent, Question, User
from app.models.enums import Role
from app.services import content_copy
from tests.conftest import auth_headers, register

URL = "/api/v1/admin/content/copy"


def test_copy_has_every_lesson_text_and_no_private_data(client, seeded, db):
    headers = auth_headers(register(client, email="private-student@example.com", name="Private Student"))
    assert client.get(URL).status_code == 401
    assert client.get(URL, headers=headers).status_code == 403
    db.scalar(select(User)).role = Role.admin
    ex = db.scalar(select(Exercise).where(Exercise.audio_transcript.is_not(None)))
    db.add(ExerciseAudio(exercise_id=ex.id, script_hash="h" * 64, data=b"ID3 secret recording", voices={"A": "v"}))
    db.commit()

    r = client.get(URL, headers=headers)
    assert r.status_code == 200 and r.headers["cache-control"] == "private, no-store"
    raw = gzip.decompress(r.content).decode()
    first, *lines = [json.loads(x) for x in raw.splitlines()]
    assert first["format"] == content_copy.FORMAT and lines[-1] == {"end": True}
    rows = {t: [x["row"] for x in lines if x.get("table") == t and "row" in x] for t in content_copy.TABLES}
    assert {x["table"]: x["count"] for x in lines if "count" in x} == {t: len(v) for t, v in rows.items()}
    for model in (Question, LessonContent, Exercise):
        assert len(rows[model.__tablename__]) == db.scalar(select(func.count()).select_from(model)) > 100
    q = db.scalar(select(Question))
    assert next(x for x in rows["questions"] if x["id"] == str(q.id))["prompt"] == q.prompt
    assert rows["exercise_audio"][0]["bytes"] == 20 and "data" not in rows["exercise_audio"][0]
    assert "private-student" not in raw and "Private Student" not in raw
