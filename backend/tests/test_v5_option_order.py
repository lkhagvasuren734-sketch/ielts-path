"""Mixing the answer order moves options only: keys, texts, right answers, recordings and level exams stay."""
import re
from collections import Counter
from types import SimpleNamespace

from sqlalchemy import select

from app.models import Course, Exercise, Lesson, Module
from app.models.enums import QuestionType
from app.seed.v5_level_lessons import apply_level_lessons
from app.seed.v5_option_order import COURSES, mix_answer_order, mix_exercise, movable
from app.seed.v5_pilot_lessons import apply_pilot_lessons

BY_PLACE = re.compile(r"\b(in )?the (first|second|third|last|middle) (option|answer|choice)\b|\bin the (first|second|third|last|middle) one\b"
                      r"|\bthe (first|second|third|last|middle) one (is|has|says|means|needs)\b|\boption [a-d1-4]\b", re.I)


def question(i, *texts, answer="a", kind=QuestionType.mcq):
    return SimpleNamespace(order_index=i, question_type=kind, prompt=f"q{i}", correct_answer={"key": answer},
                           options=[{"key": k, "text": t} for k, t in zip("abcd", texts)])


def test_lists_with_a_meaningful_order_stay():
    kept = [question(0, "9", "12", "16"), question(1, "red", "blue", "All of the above"), question(2, "Yes", "No"),
            question(3, "who", "which"), question(4, "which", "who"),
            question(5, "True", "False", "Not Given", kind=QuestionType.true_false_not_given)]
    free = question(6, "Neither", "Both of", "No idea")
    assert movable([*kept, free]) == [free]


def test_a_question_without_its_answer_is_reported_and_left_alone():
    q = question(0, "go", "goes", "going", answer="x")
    before = list(q.options)
    assert mix_exercise([q], "unit/lesson/0") == (0, [q]) and q.options == before


def snapshot(db):
    free, locked = {}, {}
    query = select(Exercise, Lesson, Course.slug).join(Lesson, Exercise.lesson_id == Lesson.id).join(Module).join(Course)
    for ex, lesson, course in db.execute(query):
        fixed = (course not in COURSES or lesson.skill.value == "listening" or lesson.slug == "level-exam"
                 or ex.audio_transcript is not None or ex.audio_url is not None)
        for q in ex.questions:
            (locked if fixed else free)[q.id] = (q.prompt, q.correct_answer, q.explanation_en, list(q.options or []))
    return free, locked


def test_right_answers_are_spread_and_a_second_run_changes_nothing(db):
    from app.seed import run as seed_run
    seed_run.run()
    pilot_missing, level_missing = apply_pilot_lessons(db)[1], apply_level_lessons(db)[1]
    db.flush()
    free, locked = snapshot(db)
    changed, unreadable = mix_answer_order(db)
    db.flush()
    db.expire_all()
    after, locked_after = snapshot(db)
    assert unreadable == [] and locked_after == locked and changed == sum(free[i] != after[i] for i in free) > 500
    for i, (*text, options) in free.items():
        *text_after, options_after = after[i]
        assert text == text_after and sorted(options, key=str) == sorted(options_after, key=str)

    places, by_place = Counter(), []
    for ex in db.scalars(select(Exercise).join(Lesson).join(Module).join(Course).where(Course.slug.in_(COURSES))):
        for q in movable(ex.questions) if ex.questions and ex.questions[0].id in free else []:
            if BY_PLACE.search(q.explanation_en or ""):  # the options have moved, so an explanation must quote them
                by_place.append((q.prompt, q.explanation_en))
            if len(q.options) == 3:
                places[[o["key"] for o in q.options].index(q.correct_answer["key"])] += 1
    assert by_place == []
    assert all(0.28 < places[p] / places.total() < 0.39 for p in range(3)), places

    assert mix_answer_order(db) == (0, [])
    # the wording step of a later run still knows the moved options, and does not move them back
    assert apply_pilot_lessons(db) == (0, pilot_missing) and apply_level_lessons(db) == (0, level_missing)
