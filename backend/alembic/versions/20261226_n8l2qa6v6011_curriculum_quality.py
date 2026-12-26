"""V6: reviewed humanisation and independent exam reading forms.

Revision ID: n8l2qa6v6011
Revises: m7k1ok9j5010
"""
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Session
from alembic import op

revision = "n8l2qa6v6011"
down_revision = "m7k1ok9j5010"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "v6_curriculum_backup",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("changes", JSONB, nullable=False),
    )
    # This is a content-only migration. The session must participate in the
    # surrounding Alembic transaction (commit never commits its outer connection).
    from app.seed.v6_quality import apply
    with Session(bind=op.get_bind(), join_transaction_mode="rollback_only") as db:
        apply(db, strict=True)
        db.commit()


def downgrade():
    # Do not roll back learner-facing content in place, as learners may have
    # answered the new exam forms. An operator can recover old fields from the
    # snapshot before reverting if needed.
    op.drop_table("v6_curriculum_backup")
