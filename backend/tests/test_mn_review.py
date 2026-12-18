"""The reviewed Mongolian translations are applied to stored content, once, by exact match."""
from sqlalchemy import delete, select, text

from app.models import AppSetting, Vocabulary
from app.seed.run import apply_mongolian_review


def test_review_corrections_are_applied_and_not_repeated(seeded, db):
    snore = db.scalar(select(Vocabulary).where(Vocabulary.word == "snore"))
    snore.definition_mn = "хорхойтох"  # the old, wrong translation
    db.execute(delete(AppSetting).where(AppSetting.key == "mn_review"))
    db.commit()
    assert apply_mongolian_review(db) > 0
    db.refresh(snore)
    assert snore.definition_mn == "хурхирах"
    assert db.execute(text("SELECT count(*) FROM lessons WHERE title_mn LIKE '%Одоо үргэлжлэх цаг: I, you%'")).scalar() == 0
    assert apply_mongolian_review(db) == 0  # unchanged list: nothing to do
