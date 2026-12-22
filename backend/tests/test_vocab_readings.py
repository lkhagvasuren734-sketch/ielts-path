"""Reading lessons of the B1 and B2 vocabulary units (seed.readings.sync_vocab_readings)."""
import re
from collections import Counter

import pytest
from sqlalchemy import select

from app.models import Course
from app.models.enums import QuestionType as Q
from app.seed import readings_vocab_b1, readings_vocab_b2
from app.seed.name_map import NAMES
from app.seed.readings import sync_vocab_readings
from app.seed.vocab_cambridge_b1 import TITLES as TITLES_B1
from app.seed.vocab_cambridge_b2 import TITLES as TITLES_B2

LEVELS = [("general-b1", readings_vocab_b1.READINGS, TITLES_B1, 190, 3), ("general-b2", readings_vocab_b2.READINGS, TITLES_B2, 250, 4)]


@pytest.mark.parametrize("_slug,readings,titles,min_words,n_mcq", LEVELS)
def test_texts_and_questions(_slug, readings, titles, min_words, n_mcq):
    assert set(readings) == {f"vocab-{k}" for k in titles}
    positions = Counter()
    for slug, (title, passage, qs) in readings.items():
        assert title and len(passage.split()) >= min_words, (slug, len(passage.split()))
        assert not re.search(r"\b(" + "|".join(NAMES) + r")\b", passage), slug  # these names are rewritten in stored content
        assert Counter(q["question_type"] for q in qs) == {Q.mcq: n_mcq, Q.true_false_not_given: 3, Q.gap_fill: 2}, slug
        assert "c" in [q["correct_answer"]["key"] for q in qs if q["question_type"] == Q.true_false_not_given], slug  # a Not Given
        for q in qs:
            assert q["explanation_en"], (slug, q["prompt"])
            if q["question_type"] == Q.gap_fill:
                word = q["correct_answer"]["accepted"][0]
                assert "___" in q["prompt"] and " " not in word and re.search(rf"\b{word}\b", passage), (slug, word)
            if q["question_type"] == Q.mcq:
                assert len({o["text"] for o in q["options"]}) == len(q["options"]) == n_mcq  # 3 options at B1, 4 at B2
                positions[q["correct_answer"]["key"]] += 1
    assert max(positions.values()) <= 0.45 * sum(positions.values()), positions  # the right answer is not always in the same place


def test_every_vocabulary_unit_gets_a_reading_before_its_check(db, seeded):
    assert sync_vocab_readings(db) == 36
    db.commit()
    db.expire_all()
    for course_slug, readings, *_ in LEVELS:
        course = db.scalar(select(Course).where(Course.slug == course_slug))
        units = [m for m in course.modules if m.slug.startswith("vocab-")]
        assert {m.slug for m in units} == set(readings)
        for m in units:
            lessons = sorted(m.lessons, key=lambda l: l.order_index)
            assert [l.slug for l in lessons] == ["words", "practice", "read-it", "check"], m.slug
            assert len({l.order_index for l in lessons}) == 4
            assert lessons[2].title_mn.startswith("Унших: ") and "Үгсийн сан" not in lessons[2].title_mn
            assert lessons[2].is_premium
    assert sync_vocab_readings(db) == 0
