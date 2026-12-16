"""Speech clips (sentence cards, level test audio) and level test attempts

Revision ID: l6j0nj8i4009
Revises: k5i9mi7h3008
Create Date: 2026-12-16 09:00:00.000000

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = 'l6j0nj8i4009'
down_revision: Union[str, Sequence[str], None] = 'k5i9mi7h3008'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "speech_clips",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("key", sa.String(length=64), nullable=False),
        sa.Column("kind", sa.String(length=20), nullable=False),
        sa.Column("data", sa.LargeBinary(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_speech_clips")),
        sa.UniqueConstraint("key", name=op.f("uq_speech_clips_key")),
    )
    op.create_table(
        "level_test_attempts",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("variant", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False),
        sa.Column("started_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("submitted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("answers", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("result", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], name=op.f("fk_level_test_attempts_user_id_users"), ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_level_test_attempts")),
    )
    op.create_index("ix_level_test_attempts_user", "level_test_attempts", ["user_id", "started_at"])


def downgrade() -> None:
    op.drop_index("ix_level_test_attempts_user", table_name="level_test_attempts")
    op.drop_table("level_test_attempts")
    op.drop_table("speech_clips")
