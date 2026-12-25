"""Audio lock: while app_settings.audio_lock is true, no recording can be changed or deleted

The rule lives in the database, so it covers the admin pages, the audio generators, seed scripts, manual SQL and the
cascades that follow the deletion of a lesson or a test. New recordings can still be added.

Revision ID: m7k1ok9j5010
Revises: l6j0nj8i4009
Create Date: 2026-12-25 09:00:00.000000

"""
from typing import Sequence, Union

from alembic import op

revision: str = 'm7k1ok9j5010'
down_revision: Union[str, Sequence[str], None] = 'l6j0nj8i4009'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

TABLES = ("exercise_audio", "ielts_audio", "speech_clips")


def upgrade() -> None:
    op.execute("""
        CREATE FUNCTION protect_recordings() RETURNS trigger LANGUAGE plpgsql AS $$
        BEGIN
            IF EXISTS (SELECT 1 FROM public.app_settings WHERE key = 'audio_lock' AND value->>'value' = 'true') THEN
                RAISE EXCEPTION 'audio_locked: % on % is blocked while the audio lock is on', TG_OP, TG_TABLE_NAME;
            END IF;
            IF TG_OP = 'UPDATE' THEN
                RETURN NEW;
            END IF;
            RETURN OLD;
        END $$""")
    for t in TABLES:
        op.execute(f"CREATE TRIGGER {t}_locked BEFORE UPDATE OR DELETE ON {t} FOR EACH ROW EXECUTE FUNCTION protect_recordings()")
        op.execute(f"CREATE TRIGGER {t}_locked_truncate BEFORE TRUNCATE ON {t} FOR EACH STATEMENT EXECUTE FUNCTION protect_recordings()")
    # A database that already holds recordings starts locked. An empty one (a new installation, tests) starts unlocked.
    op.execute("""
        INSERT INTO app_settings (key, value, description)
        SELECT 'audio_lock', '{"value": true}'::jsonb, 'Recordings cannot be replaced or deleted while this is on'
        WHERE EXISTS (SELECT 1 FROM exercise_audio) OR EXISTS (SELECT 1 FROM ielts_audio) OR EXISTS (SELECT 1 FROM speech_clips)
        ON CONFLICT (key) DO NOTHING""")


def downgrade() -> None:
    for t in TABLES:
        op.execute(f"DROP TRIGGER {t}_locked_truncate ON {t}")
        op.execute(f"DROP TRIGGER {t}_locked ON {t}")
    op.execute("DROP FUNCTION protect_recordings()")
    op.execute("DELETE FROM app_settings WHERE key = 'audio_lock'")
