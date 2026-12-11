"""ielts practice tests

Revision ID: c7a1ie1t5001
Revises: 05ad5f55d2f2
Create Date: 2026-12-11 07:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = 'c7a1ie1t5001'
down_revision: Union[str, Sequence[str], None] = '05ad5f55d2f2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('ielts_tests',
    sa.Column('slug', sa.String(length=80), nullable=False),
    sa.Column('skill', sa.String(length=20), nullable=False),
    sa.Column('title', sa.String(length=160), nullable=False),
    sa.Column('title_mn', sa.String(length=160), nullable=True),
    sa.Column('description', sa.Text(), nullable=True),
    sa.Column('description_mn', sa.Text(), nullable=True),
    sa.Column('minutes', sa.Integer(), nullable=False),
    sa.Column('order_index', sa.Integer(), nullable=False),
    sa.Column('is_published', sa.Boolean(), nullable=False),
    sa.Column('content', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_ielts_tests')),
    sa.UniqueConstraint('slug', name=op.f('uq_ielts_tests_slug'))
    )
    op.create_index('ix_ielts_tests_skill_order', 'ielts_tests', ['skill', 'order_index'], unique=False)
    op.create_table('ielts_test_attempts',
    sa.Column('user_id', sa.UUID(), nullable=False),
    sa.Column('test_id', sa.UUID(), nullable=False),
    sa.Column('answers', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('result', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('band', sa.Float(), nullable=True),
    sa.Column('seconds_used', sa.Integer(), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('id', sa.UUID(), nullable=False),
    sa.ForeignKeyConstraint(['test_id'], ['ielts_tests.id'], name=op.f('fk_ielts_test_attempts_test_id_ielts_tests'), ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['user_id'], ['users.id'], name=op.f('fk_ielts_test_attempts_user_id_users'), ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_ielts_test_attempts'))
    )
    op.create_index('ix_ielts_attempts_user_time', 'ielts_test_attempts', ['user_id', 'created_at'], unique=False)


def downgrade() -> None:
    op.drop_index('ix_ielts_attempts_user_time', table_name='ielts_test_attempts')
    op.drop_table('ielts_test_attempts')
    op.drop_index('ix_ielts_tests_skill_order', table_name='ielts_tests')
    op.drop_table('ielts_tests')
