"""A download of the lesson content exactly as it is stored, to try a content update on a test copy first.

Only the tables below are read. Students, payments, answers and settings are not in the file, and neither are the MP3 bytes:
a recording is listed with its size and SHA-256. Nothing is written to the database."""
import json
import zlib
from collections.abc import Iterator
from datetime import datetime, timezone

from sqlalchemy import text
from sqlalchemy.orm import Session

FORMAT = 1
TABLES = ("courses", "modules", "lessons", "lesson_content", "assessments", "exercises", "questions", "vocabulary", "ielts_tests",
          "exercise_audio", "ielts_audio", "speech_clips")
RECORDINGS = ("exercise_audio", "ielts_audio", "speech_clips")
SEED_MARKS = ("seed_hash", "mn_review", "currency_fix")  # fingerprints of the content updates already applied


def _lines(db: Session) -> Iterator[str]:
    db.rollback()
    db.execute(text("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY"))  # every table as of the same moment
    marks = dict(db.execute(text("SELECT key, value FROM app_settings WHERE key = ANY(:k)"), {"k": list(SEED_MARKS)}).all())
    yield json.dumps({"format": FORMAT, "created_at": datetime.now(timezone.utc).isoformat(), "seed_marks": marks,
                      "migration": db.scalar(text("SELECT version_num FROM alembic_version"))}, ensure_ascii=False)
    for table in TABLES:
        row = "to_jsonb(t)"
        if table in RECORDINGS:
            row += " - 'data' || jsonb_build_object('bytes', octet_length(t.data), 'sha256', encode(sha256(t.data), 'hex'))"
        count = 0
        for (value,) in db.execute(text(f"SELECT ({row})::text FROM {table} t ORDER BY t.id").execution_options(yield_per=200)):
            count += 1
            yield f'{{"table": "{table}", "row": {value}}}'
        yield json.dumps({"table": table, "count": count})
    yield json.dumps({"end": True})  # a download that was cut off has no such line
    db.rollback()


def stream(db: Session) -> Iterator[bytes]:
    """The copy as gzipped JSON lines, sent in pieces so that it never sits in memory as a whole."""
    z = zlib.compressobj(6, zlib.DEFLATED, 31)
    for line in _lines(db):
        if chunk := z.compress(line.encode() + b"\n"):
            yield chunk
    yield z.flush()
