from sqlalchemy import select

from app.models import Module
from app.models.enums import ContentBlockType as B
from app.seed.grammar_patches import PATCHES, apply_grammar_patches, past_simple_rules


def test_past_simple_rules_are_full_and_applied(seeded, db):
    a2 = past_simple_rules(True)
    heads = [h for h, _, _ in a2]
    assert any("-ed" in h for h in heads) and any("consonant + y" in h for h in heads) and any("Irregular verbs 1" in h for h in heads)
    text = " ".join(en for _, en, _ in a2)
    assert "study → studied" in text and "go → went → gone" in text and "didn't go" in text
    assert all(mn.strip() for _, _, mn in a2)
    assert "→ gone" not in " ".join(en for _, en, _ in past_simple_rules(False))
    apply_grammar_patches(db)
    db.commit()
    for slug in PATCHES:
        for m in db.scalars(select(Module).where(Module.slug == slug)).all():
            lesson = next(l for l in m.lessons if l.slug in ("rule", "grammar-explanation"))
            blocks = sorted(lesson.content_blocks, key=lambda b: b.order_index)
            rules = [b for b in blocks if b.block_type == B.rule]
            assert len(rules) >= 4 and (len(rules) >= 10 or slug not in ('past-simple', 'a1-past-simple')) and [b.order_index for b in blocks] == list(range(len(blocks)))
            assert blocks[len(rules)].block_type != B.rule  # examples and mistakes follow the rules
    assert apply_grammar_patches(db) == 0  # repeat is a no-op


def test_every_a0_to_b1_grammar_unit_has_a_full_explanation(seeded, db):
    from app.models import Course
    missing = []
    for slug in ("general-a0", "general-a1", "general-a2", "general-b1"):
        course = db.scalar(select(Course).where(Course.slug == slug))
        for m in course.modules:
            if any(l.slug in ("rule", "grammar-explanation") for l in m.lessons) and not m.title.startswith(("Vocabulary", "Everyday")) \
                    and m.slug not in PATCHES:
                missing.append(m.slug)
    assert not missing, missing


def test_be_explanation_does_not_require_be_with_every_verb():
    for slug in ("a0-hello-be", "be-and-basic-sentences"):
        heading, english, mongolian = PATCHES[slug]()[0]
        assert heading == "What is 'be'?"
        assert "I work. I study." in english
        assert "we always say am, is or are" not in english
        assert "am, is, are нэмэхгүй" in mongolian
