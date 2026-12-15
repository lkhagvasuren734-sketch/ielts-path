"""Lesson exercise listening audio (synthesised MP3)

Revision ID: k5i9mi7h3008
Revises: j4h8lh6g2007
Create Date: 2026-12-16 06:00:00.000000

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = 'k5i9mi7h3008'
down_revision: Union[str, Sequence[str], None] = 'j4h8lh6g2007'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "exercise_audio",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("exercise_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("script_hash", sa.String(length=64), nullable=False),
        sa.Column("data", sa.LargeBinary(), nullable=False),
        sa.Column("voices", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.ForeignKeyConstraint(["exercise_id"], ["exercises.id"], name=op.f("fk_exercise_audio_exercise_id_exercises"), ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_exercise_audio")),
        sa.UniqueConstraint("exercise_id", name=op.f("uq_exercise_audio_exercise_id")),
    )


def downgrade() -> None:
    op.drop_table("exercise_audio")
