"""IELTS listening audio (synthesised MP3 per part)

Revision ID: j4h8lh6g2007
Revises: i3g7kg5f1006
Create Date: 2026-12-15 06:00:00.000000

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = 'j4h8lh6g2007'
down_revision: Union[str, Sequence[str], None] = 'i3g7kg5f1006'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "ielts_audio",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("test_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("part_index", sa.Integer(), nullable=False),
        sa.Column("script_hash", sa.String(length=64), nullable=False),
        sa.Column("data", sa.LargeBinary(), nullable=False),
        sa.Column("voices", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.ForeignKeyConstraint(["test_id"], ["ielts_tests.id"], name=op.f("fk_ielts_audio_test_id_ielts_tests"), ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_ielts_audio")),
        sa.UniqueConstraint("test_id", "part_index", name="uq_ielts_audio_part"),
    )


def downgrade() -> None:
    op.drop_table("ielts_audio")
