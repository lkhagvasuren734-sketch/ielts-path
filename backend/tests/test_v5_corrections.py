"""The V5 text corrections fix wording only: IDs, answer keys, order and recorded material stay as they were."""
import json
import re
from pathlib import Path
from types import SimpleNamespace

import pytest
from sqlalchemy import select

from app.models import Course, Exercise, Lesson, LessonContent, Module, Question
from app.models.enums import CEFRLevel, ContentBlockType, ExerciseType, LessonType, QuestionType, Skill, Track
from app.seed import run as seed_run
from app.seed import v5_apply
from app.seed.v5_corrections import apply_corrections, contains, corrections, label
from app.services.grading import grade


def _snapshot(db):
    return {
        "keys": {q.id: ((q.correct_answer or {}).get("key"), [o["key"] for o in q.options or []], q.order_index, q.points)
                 for q in db.scalars(select(Question))},
        "recordings": {e.id: (e.audio_transcript, e.audio_url, e.data) for e in db.scalars(select(Exercise)) if e.audio_transcript},
        "media": {b.id: (b.transcript, b.media_url, b.body_en) for b in db.scalars(select(LessonContent)) if b.transcript or b.media_url},
    }


def test_the_list_is_well_formed():
    entries = corrections()
    assert entries
    for e in entries:
        assert e["kind"] in {"question", "gloss", "text"}, e
        if e["kind"] == "text":
            assert e["find"] != e["replace"] and e["units"], e
            assert e["find"] not in e["replace"], e  # otherwise a second run would change it again
        elif e["kind"] == "gloss":
            assert e["old"] != e["new"], e
        else:
            for accepted in e.get("accepted", {}).get("new", []):
                assert " / " not in accepted, e  # nobody types both alternatives
            options = [new for _, new in e.get("options", [])]
            assert len(set(options)) == len(options), e


def test_wording_managed_by_the_other_v5_lists_is_left_to_them():
    """Those lists check their exact wording on every run, so changing it here would stop a second run."""
    owned = [(r["unit"], text) for r in v5_apply.records() for text in [r["passage"], *(q["new"] for q in r["questions"])]]
    blocks = json.loads(Path(v5_apply.__file__).with_name("v5_pilot_blocks.json").read_text(encoding="utf-8"))
    owned += [(b["unit"], b[lang]) for b in blocks for lang in ("en", "mn") if b[lang]]
    for e in corrections():
        if e["kind"] == "text":
            assert not [t for unit, t in owned if unit in e["units"] and contains(t, e["find"])], e
        elif e["kind"] == "question":
            assert (e["unit"], e["prompt"]) not in owned, e


def test_a_fresh_seed_is_corrected_and_a_second_run_changes_nothing(db, monkeypatch):
    monkeypatch.setattr("app.seed.v5_corrections.corrections", lambda: [])
    seed_run.run()
    monkeypatch.undo()
    before = _snapshot(db)

    # The live site renamed some characters in the passage but not in its questions. A fresh seed still has the former
    # name in both, so there is nothing to correct there.
    passages = [p for p in db.scalars(select(Exercise.passage)) if p]
    consistent = {label(e) for e in corrections() if "within" in e and any(
        e["within"].replace(e["replace"], e["find"]) in p for p in passages) and not any(e["within"] in p for p in passages)}
    first = apply_corrections(db)
    db.flush()
    assert first.changed and set(first.unmatched) == consistent
    assert _snapshot(db) == before

    second = apply_corrections(db)
    assert second.changed == 0 and set(second.unmatched) == consistent
    prompts = " ".join(f"{q.prompt} {q.options}" for q in db.scalars(select(Question)))
    assert not re.search(r"\b(Bats|Anus)\b", prompts)


@pytest.fixture
def unit(db):
    course = Course(slug="general-a1", title="A1", track=Track.general_english, cefr_level=CEFRLevel.A1)
    module = Module(slug="unit", title="Unit", course=course)
    lesson = Lesson(slug="lesson", title="Lesson", module=module, skill=Skill.grammar, lesson_type=LessonType.grammar_exercises)
    db.add_all([course, module, lesson])
    db.flush()
    return lesson


def test_recorded_text_is_never_changed_and_missing_wording_is_reported(db, unit):
    recorded = Exercise(lesson=unit, title="Listen", skill=Skill.listening, exercise_type=ExerciseType.listening_comprehension,
                        audio_transcript="A bad word.", passage="A bad word.")
    silent = Exercise(lesson=unit, title="Read", skill=Skill.reading, exercise_type=ExerciseType.reading_comprehension, passage="A bad word.")
    media = LessonContent(lesson=unit, block_type=ContentBlockType.audio, body_en="A bad word.", transcript="A bad word.")
    db.add_all([recorded, silent, media])
    db.flush()
    report = apply_corrections(db, [
        {"kind": "text", "units": ["unit"], "find": "bad word", "replace": "good word"},
        {"kind": "text", "units": ["unit"], "find": "not there", "replace": "still not there!"},
    ])
    assert silent.passage == "A good word."
    assert recorded.audio_transcript == recorded.passage == media.body_en == media.transcript == "A bad word."
    assert len(report.unmatched) == 1 and "not there" in report.unmatched[0]


def test_a_question_changes_only_when_it_is_the_reviewed_one(db, unit):
    ex = Exercise(lesson=unit, title="Practice", skill=Skill.grammar, exercise_type=ExerciseType.multiple_choice)
    db.add(ex)
    for i, texts in enumerate((["a", "b"], ["a", "edited by a teacher"])):
        ex.questions.append(Question(order_index=i, question_type=QuestionType.mcq, prompt="Same ___", correct_answer={"key": "b"},
                                     options=[{"key": k, "text": t} for k, t in zip("ab", texts)]))
    db.flush()
    apply_corrections(db, [{"kind": "question", "unit": "unit", "prompt": "Same ___", "options": [["a", "c"], ["b", "b"]]}])
    reviewed, edited = ex.questions
    assert reviewed.options == [{"key": "a", "text": "c"}, {"key": "b", "text": "b"}] and reviewed.correct_answer == {"key": "b"}
    assert edited.options[0]["text"] == "a"


def _q(prompt, *accepted, kind=QuestionType.error_correction):
    return SimpleNamespace(question_type=kind, prompt=prompt, correct_answer={"accepted": list(accepted)})


@pytest.mark.parametrize("prompt, accepted, given, expected", [
    ("She don't like tea.", "She doesn't like tea.", "She does not like tea.", True),
    ("She don't like tea.", "She doesn't like tea.", "She do not like tea.", False),
    ("He can to swim not.", "He cannot swim.", "He can’t swim", True),
    ("He have been ill.", "He has been ill.", "He's been ill.", True),
    ("He are ill.", "He is ill.", "He's ill.", True),
    ("I will not go tomorrow yet.", "I won't go tomorrow.", "I will not go tomorrow.", True),
    ("Yes, I'm.", "Yes, I am.", "Yes, I'm.", False),               # the short form is the mistake
    ("This is Ben book.", "This is Ben's book.", "This is Ben is book.", False),
    ("I like it", "I'd like it.", "I would like it.", False),        # 'd can be had or would
])
def test_short_and_long_forms_are_the_same_answer(prompt, accepted, given, expected):
    assert grade(_q(prompt, accepted), {"text": given}) is expected


def test_gaps_still_need_the_exact_form():
    assert grade(_q("I am → ___", "I'm", kind=QuestionType.gap_fill), {"text": "I am"}) is False
    assert grade(_q("Write the short form: She is here.", "She's here.", kind=QuestionType.transformation), {"text": "She is here."}) is False
