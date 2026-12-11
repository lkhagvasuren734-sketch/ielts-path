"""one active session per user

Revision ID: f0d4hd2c8003
Revises: e9c3gc1b7002
Create Date: 2026-12-11 10:30:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = 'f0d4hd2c8003'
down_revision: Union[str, Sequence[str], None] = 'e9c3gc1b7002'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('users', sa.Column('active_session_id', sa.UUID(), nullable=True))


def downgrade() -> None:
    op.drop_column('users', 'active_session_id')
