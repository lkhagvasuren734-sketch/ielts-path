"""onboarding answers and feedback messages

Revision ID: d8b2fb0a6001
Revises: c7a1ie1t5001
Create Date: 2026-12-11 09:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = 'd8b2fb0a6001'
down_revision: Union[str, Sequence[str], None] = 'c7a1ie1t5001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('user_profiles', sa.Column('age', sa.Integer(), nullable=True))
    op.add_column('user_profiles', sa.Column('referral_source', sa.String(length=20), nullable=True))
    op.add_column('user_profiles', sa.Column('target_level', sa.String(length=2), nullable=True))
    op.create_check_constraint(op.f('ck_user_profiles_age_range'), 'user_profiles', 'age IS NULL OR age BETWEEN 5 AND 99')
    op.create_table('feedback_messages',
    sa.Column('user_id', sa.UUID(), nullable=False),
    sa.Column('category', sa.String(length=20), nullable=False),
    sa.Column('message', sa.Text(), nullable=False),
    sa.Column('reply', sa.Text(), nullable=True),
    sa.Column('replied_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('replied_by', sa.UUID(), nullable=True),
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['replied_by'], ['users.id'], name=op.f('fk_feedback_messages_replied_by_users'), ondelete='SET NULL'),
    sa.ForeignKeyConstraint(['user_id'], ['users.id'], name=op.f('fk_feedback_messages_user_id_users'), ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_feedback_messages'))
    )
    op.create_index('ix_feedback_user', 'feedback_messages', ['user_id', 'created_at'], unique=False)
    op.create_index('ix_feedback_replied', 'feedback_messages', ['replied_at'], unique=False)


def downgrade() -> None:
    op.drop_index('ix_feedback_replied', table_name='feedback_messages')
    op.drop_index('ix_feedback_user', table_name='feedback_messages')
    op.drop_table('feedback_messages')
    op.drop_constraint(op.f('ck_user_profiles_age_range'), 'user_profiles', type_='check')
    op.drop_column('user_profiles', 'target_level')
    op.drop_column('user_profiles', 'referral_source')
    op.drop_column('user_profiles', 'age')
