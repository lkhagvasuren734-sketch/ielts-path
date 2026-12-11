"""exercise variant (level exam versions)

Revision ID: g1e5ie3d9004
Revises: f0d4hd2c8003
Create Date: 2026-12-11 11:30:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = 'g1e5ie3d9004'
down_revision: Union[str, Sequence[str], None] = 'f0d4hd2c8003'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('exercises', sa.Column('variant', sa.Integer(), nullable=True))


def downgrade() -> None:
    op.drop_column('exercises', 'variant')
