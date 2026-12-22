"""Practice Tests 1-4 of the IELTS Practice course: one module per test, one lesson per part (Listening Sections 1-4,
Reading Passages 1-3, Writing Tasks 1-2, Speaking Parts 1-3). They work like every other lesson: a Check button, explanations
and retries, with no overall time limit. All content is our own.

Additive: modules and lessons are matched by slug, so running the seed again never changes a stored test."""
import importlib
import logging
import re

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Course, Lesson, LessonContent, Module
from app.models.enums import ContentBlockType as B
from app.models.enums import ExerciseType as E
from app.models.enums import LessonType as LT
from app.models.enums import QuestionType as Q
from app.models.enums import Skill as S
from app.seed.builder import _exercise, speaking, writing
from app.seed.practice_writing_speaking import SPEAKING, WRITING
from app.services.curriculum import PRACTICE_TEST_PREFIX

log = logging.getLogger(__name__)
COUNT = 4
_TYPES = {"mcq": Q.mcq, "matching": Q.matching, "tfng": Q.true_false_not_given, "ynng": Q.yes_no_not_given, "gap_fill": Q.gap_fill}
_RANGE_EN = re.compile(r"(Questions?) (\d+)(?:-(\d+))?:")
_RANGE_MN = re.compile(r"(^|\s{2,})(\d+)(?:-(\d+))?:")


def _shift(start: int, a: str, b: str | None) -> str:
    return f"{int(a) - start + 1}" + (f"-{int(b) - start + 1}" if b else "")


def renumber(en: str, mn: str) -> tuple[str, str]:
    """"Questions 11-14: ..." -> "Questions 1-4: ...", because each lesson numbers its own questions from 1."""
    start = int(_RANGE_EN.search(en).group(2))
    return (_RANGE_EN.sub(lambda m: f"{m[1]} {_shift(start, m[2], m[3])}:", en),
            _RANGE_MN.sub(lambda m: f"{m[1]}{_shift(start, m[2], m[3])}:", mn))


def _questions(items: list[dict]) -> list[dict]:
    # "Which paragraph...?" options are letters without text; a lesson shows and reports the option text, so it is the letter itself
    return [dict(question_type=_TYPES[q["type"]], prompt=q["prompt"], options=[{**o, "text": o["text"] or o["key"]} for o in q.get("options") or []] or None,
                 correct_answer=q["answer"], explanation_en=q["explanation"]) for q in items]


def _transcript(part: dict) -> str:
    """A talk by one person has no speaker label in the script; add it so the recording uses the voice chosen for it."""
    names = list(part["voices"])
    text = part["transcript"].strip()
    return f"{names[0]}: {text}" if len(names) == 1 else text


def _objective_lesson(slug: str, skill: S, label: str, label_mn: str, part: dict, order: int) -> Lesson:
    listening = skill == S.listening
    en, mn = renumber(part["instructions"], part["instructions_mn"])
    lesson = Lesson(slug=slug, title=f"{label} {part['title']}", title_mn=f"{label_mn} {part['title_mn']}",
                    lesson_type=LT.listening if listening else LT.reading, skill=skill, order_index=order,
                    estimated_minutes=part["minutes"], is_published=True)
    extra = (dict(audio_transcript=_transcript(part), max_plays=2, data={"voices": part["voices"]}) if listening else dict(passage=part["passage"]))
    lesson.exercises.append(_exercise(part["title"].split(": ", 1)[1], E.listening_comprehension if listening else E.reading_comprehension, skill,
                                      _questions(part["questions"]), en, mn, **extra))
    return lesson


def _model_answer(heading: str, text: str, order: int) -> LessonContent:
    """Shown closed below the task, so the student writes or speaks first."""
    return LessonContent(block_type=B.text, order_index=order, heading=heading, body_en=text, data={"collapsed": True})


def _writing_lessons(n: int) -> list[Lesson]:
    t1, t2 = WRITING[n]["task1"], WRITING[n]["task2"]
    one = Lesson(slug="writing-task-1", title="Writing Task 1", title_mn="Бичих 1-р даалгавар", lesson_type=LT.writing, skill=S.writing,
                 order_index=7, estimated_minutes=20, is_published=True)
    one.content_blocks.append(_model_answer("Model answer", t1["model"], 0))
    one.exercises.append(_exercise("Write your report", E.writing_task, S.writing, [writing(t1["prompt"], min_words=150)],
                                   "You should spend about 20 minutes on this task.", "Энэ даалгаварт 20 минут орчим зарцуулна уу.",
                                   data={"figure_svg": t1["svg"], "figure_alt": t1["alt"]}))
    two = Lesson(slug="writing-task-2", title="Writing Task 2", title_mn="Бичих 2-р даалгавар", lesson_type=LT.writing, skill=S.writing,
                 order_index=8, estimated_minutes=40, is_published=True)
    two.content_blocks.append(_model_answer("Model answer", t2["model"], 0))
    two.exercises.append(_exercise("Write your essay", E.writing_task, S.writing, [writing(t2["prompt"], min_words=250)],
                                   "You should spend about 40 minutes on this task. Give reasons for your answer and include any relevant examples from your own knowledge or experience.",
                                   "Энэ даалгаварт 40 минут орчим зарцуулна уу. Хариултаа үндэслэж, өөрийн мэдлэг, туршлагаас жишээ оруулна уу."))
    return [one, two]


def _speaking_lessons(n: int) -> list[Lesson]:
    d = SPEAKING[n]
    # The slugs start with part-1, part-2 and part-3: the speaking feedback reads the part from them.
    out = []
    for i, (slug, title, title_mn, minutes) in enumerate([
            ("part-1-interview", "Speaking Part 1: interview", "Ярих 1-р хэсэг: ярилцлага", 5),
            ("part-2-cue-card", "Speaking Part 2: cue card", "Ярих 2-р хэсэг: картан даалгавар", 4),
            ("part-3-discussion", "Speaking Part 3: discussion", "Ярих 3-р хэсэг: хэлэлцүүлэг", 5)]):
        out.append(Lesson(slug=slug, title=title, title_mn=title_mn, lesson_type=LT.speaking, skill=S.speaking, order_index=9 + i,
                          estimated_minutes=minutes, is_published=True))
    for i, (topic, questions) in enumerate(d["part1"]):
        out[0].exercises.append(_exercise(topic, E.speaking_task, S.speaking, [speaking(q) for q in questions], "Answer each question in 20-30 seconds.",
                                          "Асуулт бүрт 20-30 секунд хариулна уу.", i))
    out[1].content_blocks.append(_model_answer("Sample answer", d["sample"], 0))
    out[1].exercises.append(_exercise("Cue card", E.speaking_task, S.speaking, [speaking(d["cue"])], "You have 1 minute to prepare. Then speak for 1-2 minutes.",
                                      "Бэлтгэхэд 1 минут. Дараа нь 1-2 минут ярина."))
    out[2].exercises.append(_exercise("Discussion", E.speaking_task, S.speaking, [speaking(q) for q in d["part3"]], "Answer each question in 40-60 seconds.",
                                      "Асуулт бүрт 40-60 секунд хариулна уу."))
    return out


def build_lessons(n: int) -> list[Lesson]:
    parts = importlib.import_module(f"app.seed.practice_listening_{n}").PARTS
    passages = importlib.import_module(f"app.seed.practice_reading_{n}").TEST
    return ([_objective_lesson(f"listening-section-{i + 1}", S.listening, "Listening", "Сонсгол", p, i) for i, p in enumerate(parts)]
            + [_objective_lesson(f"reading-passage-{i + 1}", S.reading, "Reading", "Уншлага", p, 4 + i) for i, p in enumerate(passages)]
            + _writing_lessons(n) + _speaking_lessons(n))


def seed_practice_tests(db: Session, course: Course) -> int:
    added = 0
    for n in range(1, COUNT + 1):
        slug = f"{PRACTICE_TEST_PREFIX}{n}"
        m = db.scalar(select(Module).where(Module.course_id == course.id, Module.slug == slug))
        if m is None:
            m = Module(course=course, slug=slug, title=f"Full Practice Test {n}", title_mn=f"Бүтэн дасгал тест {n}",
                       description="A complete test in all four skills: 40 Listening and 40 Reading questions, two Writing tasks and a Speaking interview. "
                                   "Do the parts in any order and check your answers as you go.",
                       description_mn="Дөрвөн чадварын бүтэн тест: Сонсгол 40, Уншлага 40 асуулт, Бичих 2 даалгавар, Ярианы ярилцлага. "
                                      "Хэсгүүдийг дурын дарааллаар хийж, хариултаа тухай бүр шалгана.",
                       grammar_topic="ielts_practice_test", order_index=10 + n, is_published=True)
            db.add(m)
            db.flush()
        have = {x.slug for x in m.lessons}
        for lesson in build_lessons(n):
            if lesson.slug not in have:
                m.lessons.append(lesson)
                added += 1
    db.flush()
    log.info("seed: added %d practice test lessons", added)
    return added
