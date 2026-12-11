"""payment upgrade link

Revision ID: e9c3gc1b7002
Revises: d8b2fb0a6001
Create Date: 2026-12-11 10:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = 'e9c3gc1b7002'
down_revision: Union[str, Sequence[str], None] = 'd8b2fb0a6001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('payments', sa.Column('upgrade_from_subscription_id', sa.UUID(), nullable=True))
    op.create_foreign_key(op.f('fk_payments_upgrade_from_subscription_id_subscriptions'), 'payments', 'subscriptions',
                          ['upgrade_from_subscription_id'], ['id'], ondelete='SET NULL')


def downgrade() -> None:
    op.drop_constraint(op.f('fk_payments_upgrade_from_subscription_id_subscriptions'), 'payments', type_='foreignkey')
    op.drop_column('payments', 'upgrade_from_subscription_id')
