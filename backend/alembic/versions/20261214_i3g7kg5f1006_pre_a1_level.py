"""Pre-A1 (A0) level: widen the CEFR check constraints

Revision ID: i3g7kg5f1006
Revises: h2f6jf4e0005
Create Date: 2026-12-14 06:00:00.000000

"""
from typing import Sequence, Union

from alembic import op

revision: str = 'i3g7kg5f1006'
down_revision: Union[str, Sequence[str], None] = 'h2f6jf4e0005'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

# (table, constraint, column)
CHECKS = [
    ("courses", "course_level", "cefr_level"),
    ("user_profiles", "cefr_self", "self_reported_level"),
    ("user_profiles", "cefr_current", "current_level"),
    ("vocabulary", "vocab_level", "cefr_level"),
    ("assessment_results", "result_cefr", "estimated_cefr"),
]


def _set(levels: list[str]) -> None:
    lst = ", ".join(f"'{x}'" for x in levels)
    for table, name, col in CHECKS:
        op.drop_constraint(name, table, type_="check")
        op.create_check_constraint(name, table, f"{col} IN ({lst})")


def upgrade() -> None:
    _set(["A0", "A1", "A2", "B1", "B2", "C1", "C2"])
    # Pre-A1 repeats a few very basic words that A1 also lists, so a word is unique per level.
    op.drop_constraint("uq_vocabulary_word_pos", "vocabulary", type_="unique")
    op.create_unique_constraint("uq_vocabulary_word_pos", "vocabulary", ["word", "part_of_speech", "cefr_level"])


def downgrade() -> None:
    op.execute("DELETE FROM vocabulary WHERE cefr_level = 'A0'")
    op.drop_constraint("uq_vocabulary_word_pos", "vocabulary", type_="unique")
    op.create_unique_constraint("uq_vocabulary_word_pos", "vocabulary", ["word", "part_of_speech"])
    for table, _, col in CHECKS:
        op.execute(f"UPDATE {table} SET {col} = 'A1' WHERE {col} = 'A0'")
    _set(["A1", "A2", "B1", "B2", "C1", "C2"])
