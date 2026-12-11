"""Grammar units and level exams for the General English path.

Every tense and every grammar point is its own unit (a module) with four lessons:
  1. the rule (form, use, examples, common mistakes, quick check)
  2. practice (multiple choice, completion, error correction, transformation)
  3. use it (a short writing task and a speaking task with the new grammar)
  4. unit check (70% to pass)
Each level ends with a level exam (from B1 up: grammar, listening and writing parts). Passing it moves the student up.

Seeding is additive and safe to run on every start: missing units are added, units are put in the order of the
level map, and a level exam is (re)built only while no student has answered it.
"""
import logging

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Answer, Course, Exercise, Lesson, LessonContent, Module, Question
from app.models.enums import CEFRLevel
from app.models.enums import ContentBlockType as B
from app.models.enums import ExerciseType as E
from app.models.enums import LessonType as LT
from app.models.enums import Skill as S
from app.seed.builder import _add_questions, _exercise, speaking, writing
from app.seed.exam_sections import SECTIONS
from app.services.levels import LEVEL_EXAM_SLUG

log = logging.getLogger("seed")


def _tag(qs, tag):
    return [{**q, "grammar_tag": q.get("grammar_tag") or tag} for q in qs]


def build_unit(course: Course, order: int, d: dict) -> Module:
    tag = d["topic"]
    m = Module(course=course, slug=d["slug"], title=d["title"], title_mn=d["title_mn"], description=d["summary"],
               description_mn=d["summary_mn"], grammar_topic=tag, order_index=order, is_published=True)

    l1 = Lesson(slug="rule", title=f"{d['title']}: the rule", title_mn=f"{d['title_mn']}: дүрэм", summary=d["summary"],
                summary_mn=d["summary_mn"], lesson_type=LT.grammar_explanation, skill=S.grammar, order_index=0,
                estimated_minutes=12, is_published=True)
    blocks = [LessonContent(block_type=B.rule, heading=h, body_en=en, body_mn=mn) for h, en, mn in d["rules"]]
    if d.get("form"):
        blocks.append(LessonContent(block_type=B.example, heading="Form", data={"items": [{"en": en, "mn": mn} for en, mn in d["form"]]}))
    blocks.append(LessonContent(block_type=B.example, heading="Examples", data={"items": [{"en": en, "mn": mn} for en, mn in d["examples"]]}))
    blocks.append(LessonContent(block_type=B.common_mistake, heading="Common mistakes", data={"items": [
        {"wrong": w, "right": r, "why_en": we, "why_mn": wm} for w, r, we, wm in d["mistakes"]]}))
    for en, mn in d.get("tips", []):
        blocks.append(LessonContent(block_type=B.tip, body_en=en, body_mn=mn))
    for i, b in enumerate(blocks):
        b.order_index = i
        l1.content_blocks.append(b)
    l1.exercises.append(_exercise("Quick check", E.multiple_choice, S.grammar, _tag(d["mcq"][:2], tag),
                                  "Choose the correct answer.", "Зөв хариултыг сонгоно уу."))

    l2 = Lesson(slug="practice", title=f"{d['title']}: practice", title_mn=f"{d['title_mn']}: дасгал",
                lesson_type=LT.grammar_exercises, skill=S.grammar, order_index=1, estimated_minutes=12, is_published=True)
    sets = [("Multiple choice", E.multiple_choice, d["mcq"][2:], "Choose the correct answer.", "Зөв хариултыг сонгоно уу."),
            ("Complete the sentences", E.sentence_completion, d["gaps"], "Write the correct form.", "Зөв хэлбэрийг бичнэ үү."),
            ("Correct the mistakes", E.error_correction, d.get("fixes", []), "Rewrite the sentence correctly.",
             "Алдаатай өгүүлбэрийг зөв болгож бичнэ үү."),
            ("Rewrite the sentences", E.sentence_transformation, d.get("trans", []), "Rewrite the sentence as instructed.",
             "Зааврын дагуу өгүүлбэрийг хувиргаж бичнэ үү.")]
    for o, (title, et, qs, ie, im) in enumerate(s for s in sets if s[2]):
        l2.exercises.append(_exercise(title, et, S.grammar, _tag(qs, tag), ie, im, o))

    w_en, w_mn, words = d["write"]
    l3 = Lesson(slug="use-it", title=f"{d['title']}: use it", title_mn=f"{d['title_mn']}: хэрэглэе",
                lesson_type=LT.writing, skill=S.writing, order_index=2, estimated_minutes=15, is_published=True)
    l3.content_blocks.append(LessonContent(block_type=B.task_prompt, order_index=0, heading="Your task", body_en=w_en, body_mn=w_mn))
    l3.exercises.append(_exercise("Write", E.writing_task, S.writing, [writing(w_en, w_mn, words, tag)], w_en, w_mn, 0))
    l3.exercises.append(_exercise("Speak", E.speaking_task, S.speaking, [speaking(en, mn) for en, mn in d["speak"]],
                                  "Answer out loud for 30–60 seconds. Use the new grammar.",
                                  "30–60 секунд чангаар хариулна уу. Шинэ дүрмээ ашиглаарай.", 1))

    l4 = Lesson(slug="unit-check", title=f"{d['title']}: unit check", title_mn=f"{d['title_mn']}: нэгжийн шалгалт",
                lesson_type=LT.revision, skill=S.grammar, order_index=3, estimated_minutes=10, pass_score=70, is_published=True)
    l4.exercises.append(_exercise("Unit check", E.mixed_review, S.grammar, _tag(d["check"], tag),
                                  "Answer all questions. You need 70% to finish the unit.",
                                  "Бүх асуултад хариулна уу. Нэгжийг дуусгахын тулд 70% авна."))
    m.lessons.extend([l1, l2, l3, l4])
    return m


def _strip(q: Question) -> dict:
    return dict(question_type=q.question_type, prompt=q.prompt, prompt_mn=q.prompt_mn, options=q.options,
                correct_answer=q.correct_answer, explanation_en=q.explanation_en, explanation_mn=q.explanation_mn,
                grammar_tag=q.grammar_tag, difficulty=q.difficulty)


def _exam_questions(modules: list[Module], per_module: int) -> list[dict]:
    """Take objective questions from each unit's final check (or a legacy module's revision lesson)."""
    out = []
    for m in modules:
        last = max(m.lessons, key=lambda l: l.order_index)
        qs = [q for e in last.exercises for q in e.questions if q.question_type not in ("open_writing", "open_speaking")]
        # Spread the picks across the check instead of always taking the first ones.
        step = max(1, len(qs) // per_module)
        out.extend(_strip(q) for q in qs[::step][:per_module])
    return out


def sync_level(db: Session, course: Course, order: list[str], units: dict[str, dict], level: CEFRLevel,
               exam_extra: list[dict], per_module: int = 3) -> int:
    """Add missing units, apply the order from the level map, and keep the level exam last."""
    by_slug = {m.slug: m for m in course.modules}
    added = 0
    for i, slug in enumerate(order):
        m = by_slug.get(slug)
        if m is None:
            if slug not in units:
                raise KeyError(f"{level}: unknown module {slug}")
            m = build_unit(course, i, units[slug])
            db.add(m)
            by_slug[slug] = m
            added += 1
        m.order_index = i
    db.flush()

    exam = by_slug.get(LEVEL_EXAM_SLUG)
    content = [by_slug[s] for s in order]
    grammar_qs = _exam_questions(content, per_module) + exam_extra
    sections = SECTIONS.get(level.value)
    nxt = {"A1": "A2", "A2": "B1", "B1": "B2", "B2": "C1", "C1": "C2"}.get(level.value)
    title, title_mn = f"{level.value} level exam", f"{level.value} түвшний шалгалт"
    if sections:
        desc = (f"Three parts: grammar, listening and writing. Pass with an average of 70% and at least 50% in every part"
                + (f" to move up to {nxt}." if nxt else "."))
        desc_mn = ("Гурван хэсэгтэй: дүрэм, сонсгол, бичих. Дунджаар 70%, хэсэг бүрт 50%-иас доошгүй авбал"
                   + (f" {nxt} түвшин нээгдэнэ." if nxt else " түвшнээ дүүргэнэ."))
    else:
        desc = f"Covers every unit in {level.value}. Score 70% or more to move up" + (f" to {nxt}." if nxt else ".")
        desc_mn = f"{level.value} түвшний бүх нэгжийг хамарна. 70%-иас дээш авбал" + (f" {nxt} түвшин нээгдэнэ." if nxt else " түвшнээ дүүргэнэ.")
    desc += " Your answers build a personal study plan."
    desc_mn += " Таны хариултаар хувийн суралцах төлөвлөгөө гарна."
    if exam is None:
        exam = Module(course=course, slug=LEVEL_EXAM_SLUG, title=title, title_mn=title_mn, grammar_topic="level_exam",
                      order_index=len(order), is_published=True)
        exam.lessons.append(Lesson(slug=LEVEL_EXAM_SLUG, title=title, title_mn=title_mn, lesson_type=LT.revision, skill=S.grammar,
                                   order_index=0, estimated_minutes=30, pass_score=70, is_published=True))
        db.add(exam)
        db.flush()
    exam.order_index = len(order)
    lesson = exam.lessons[0]
    exam.description, exam.description_mn = desc, desc_mn
    lesson.summary, lesson.summary_mn = desc, desc_mn
    lesson.estimated_minutes = 60 if sections else 30

    exercises = [(Exercise(title="Part 1 · Grammar" if sections else title, exercise_type=E.mixed_review, skill=S.grammar, order_index=0,
                           instructions_en="Answer every question." + ("" if sections else " You need 70% to pass. You can retake the exam."),
                           instructions_mn="Бүх асуултад хариулна уу." + ("" if sections else " Тэнцэхийн тулд 70% авна. Дахин өгөх боломжтой.")),
                  grammar_qs)]
    if sections:
        li = sections["listening"]
        exercises.append((Exercise(title=li["title"], exercise_type=E.listening_comprehension, skill=S.listening, order_index=1,
                                   instructions_en="Listen to the recording (you can play it twice), then answer the questions.",
                                   instructions_mn="Бичлэгийг сонсоод (2 удаа сонсох боломжтой) асуултуудад хариулна уу.",
                                   audio_transcript=li["transcript"], max_plays=2), li["questions"]))
        w_en, w_mn, words = sections["writing"]
        exercises.append((Exercise(title="Part 3 · Writing", exercise_type=E.writing_task, skill=S.writing, order_index=2,
                                   instructions_en=w_en, instructions_mn=w_mn), [writing(w_en, w_mn, words)]))
    expected = sum(len(qs) for _, qs in exercises)
    qids = [q.id for e in lesson.exercises for q in e.questions]
    used = qids and db.scalar(select(Answer.id).where(Answer.question_id.in_(qids)).limit(1))
    if not used and (len(qids) != expected or len(lesson.exercises) != len(exercises)):
        for e in list(lesson.exercises):
            lesson.exercises.remove(e)
        db.flush()
        for ex, qs in exercises:
            _add_questions(ex, qs)
            lesson.exercises.append(ex)
        log.info("built level exam %s: %d parts, %d questions", level.value, len(exercises), expected)
    db.flush()
    return added


def seed_levels(db: Session) -> None:
    from app.seed.level_map import LEVELS
    total = 0
    for level, slug, order, units, extra in LEVELS:
        course = db.scalar(select(Course).where(Course.slug == slug))
        if course is None:
            continue
        total += sync_level(db, course, order, units, level, extra, per_module=max(2, round(40 / len(order))))
    log.info("grammar units added: %d", total)
