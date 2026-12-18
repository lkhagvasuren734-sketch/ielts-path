"""Units from the V4 lesson package that the site did not have: a speaking and pronunciation lab at every level, the Form B
independent transfer checks (A0-C2) and the B2-C2 evidence / argument workshops. The data (v4_units.json) is built by
scripts/build_v4_units.py from the markdown export. Idempotent: a unit whose title already exists in the course is skipped.

Placement: labs and workshops go before the level-up exam; the Form B check goes after it, so it can be taken on a later day."""
import json
import pathlib
import re

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Course, Exercise, Lesson, LessonContent, Module, Question
from app.models.enums import ContentBlockType, ExerciseType as E, LessonType as LT, QuestionType as Q, Skill as S
from app.services.levels import LEVEL_EXAM_SLUG

LESSON_TYPES = {"practice": (LT.grammar_exercises, S.grammar), "grammar_exercises": (LT.grammar_exercises, S.grammar),
                "grammar_explanation": (LT.grammar_explanation, S.grammar), "revision": (LT.revision, S.grammar),
                "reading": (LT.reading, S.reading), "listening": (LT.listening, S.listening), "writing": (LT.writing, S.writing),
                "speaking": (LT.speaking, S.speaking), "vocabulary": (LT.vocabulary, S.vocabulary)}
EXERCISE_TYPES = {S.reading: E.reading_comprehension, S.listening: E.listening_comprehension, S.writing: E.writing_task,
                  S.speaking: E.speaking_task, S.vocabulary: E.vocabulary_practice, S.grammar: E.mixed_review}
CYRILLIC = re.compile(r"[\u0400-\u04FF]")


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:70]


def _mn(text):
    return text if text and CYRILLIC.search(text) else None


def _question(q: dict, skill: S, instructions: str, idx: int) -> Question:
    answer, options = q["answer"], q["options"]
    base = dict(order_index=idx, prompt=q["prompt"], explanation_en=q["why"] or None, points=1, difficulty=2)
    if options:
        keys = "abcdefgh"
        return Question(question_type=Q.mcq, options=[{"key": keys[i], "text": t} for i, t in enumerate(options)],
                        correct_answer={"key": answer["key"]}, **base)
    if answer is None:
        if skill == S.speaking:
            return Question(question_type=Q.open_speaking, **{k: v for k, v in base.items() if k != "explanation_en"})
        m = re.search(r"(\d+)\s*[–-]\s*(\d+) words|at least (\d+) words|(\d+) words", q["prompt"])
        words = next((int(g) for g in (m.groups() if m else ()) if g), 30)
        return Question(question_type=Q.open_writing, min_words=words, **{k: v for k, v in base.items() if k != "explanation_en"})
    accepted = answer["accepted"]
    if all(len(a.split()) <= 3 for a in accepted):
        return Question(question_type=Q.gap_fill, correct_answer={"accepted": accepted}, **base)
    # a longer answer in the learner's own words cannot be matched literally: it gets written feedback instead
    return Question(question_type=Q.open_writing, min_words=4, **{k: v for k, v in base.items() if k != "explanation_en"})


def _lesson(spec: dict, order: int, module: Module) -> Lesson:
    ltype, skill = LESSON_TYPES[spec["type"]]
    lesson = Lesson(module=module, slug=f"{spec['type']}-{order + 1}", title=spec["title"], title_mn=_mn(spec["title_mn"]),
                    lesson_type=ltype, skill=skill, order_index=order, estimated_minutes=min(180, max(1, spec["minutes"])),
                    is_premium=spec["premium"], is_published=True)
    for i, b in enumerate(spec["blocks"]):
        lesson.content_blocks.append(LessonContent(block_type=ContentBlockType.text, order_index=i, heading=b["heading"],
                                                   body_en=b["en"] or None, body_mn=b["mn"]))
    for j, ex in enumerate(spec["exercises"]):
        e = Exercise(title=ex["title"][:200], instructions_en=ex["instructions"] or None, exercise_type=EXERCISE_TYPES[skill],
                     skill=skill, order_index=j, passage=ex["passage"], audio_transcript=ex["transcript"])
        for k, q in enumerate(ex["questions"]):
            e.questions.append(_question(q, skill, ex["instructions"], k))
        lesson.exercises.append(e)
    return lesson


def import_v4_units(db: Session) -> int:
    path = pathlib.Path(__file__).with_name("v4_units.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    added = 0
    for course_slug, units in data.items():
        course = db.scalar(select(Course).where(Course.slug == course_slug))
        if course is None:
            continue
        mods = sorted(course.modules, key=lambda m: m.order_index)
        have = {m.title for m in mods}
        new = [u for u in units if u["title"] not in have]
        if not new:
            continue
        exam = next((m for m in mods if any(l.slug == LEVEL_EXAM_SLUG for l in m.lessons)), None)
        before = [m for m in mods if exam is None or m.order_index < exam.order_index]
        after = [m for m in mods if m not in before]
        built = {}
        for u in new:
            m = Module(course=course, slug=_slug(u["title"]), title=u["title"][:160], title_mn=_mn(u["subtitle"]),
                       description=u["description"] or None, order_index=0, is_published=True)
            for i, ls in enumerate(u["lessons"]):
                _lesson(ls, i, m)
            db.add(m)
            built[u["title"]] = (u, m)
        new_before = [m for u, m in built.values() if not u["after_exam"]]
        new_after = [m for u, m in built.values() if u["after_exam"]]
        order = before + new_before + after + new_after
        for i, m in enumerate(order):
            m.order_index = i
        added += len(built)
    db.commit()
    return added
