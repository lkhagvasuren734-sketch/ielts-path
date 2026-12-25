"""BORO, the AI study helper: questions, answers and cost

Revision ID: n8l2pl0k6011
Revises: m7k1ok9j5010
Create Date: 2026-12-25 15:00:00.000000

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = 'n8l2pl0k6011'
down_revision: Union[str, Sequence[str], None] = 'm7k1ok9j5010'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'boro_messages',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('lesson_id', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('status', sa.String(length=10), nullable=False),
        sa.Column('question', sa.Text(), nullable=True),
        sa.Column('answer', sa.Text(), nullable=True),
        sa.Column('model', sa.String(length=80), nullable=False),
        sa.Column('input_tokens', sa.Integer(), nullable=True),
        sa.Column('output_tokens', sa.Integer(), nullable=True),
        sa.Column('cost_usd', sa.Numeric(precision=10, scale=6), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], name=op.f('fk_boro_messages_user_id_users'), ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['lesson_id'], ['lessons.id'], name=op.f('fk_boro_messages_lesson_id_lessons'), ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id', name=op.f('pk_boro_messages')),
    )
    op.create_index('ix_boro_user', 'boro_messages', ['user_id', 'created_at'])
    op.create_index('ix_boro_created', 'boro_messages', ['created_at'])


def downgrade() -> None:
    op.drop_table('boro_messages')
