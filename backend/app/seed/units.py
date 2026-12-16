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
from app.seed import exam_variants_a0, exam_variants_b1, exam_variants_b2, exam_variants_c1, exam_variants_c2

EXAM_VERSIONS = 10
VARIANTS = {lv: dict(listen=m.LISTEN, write=m.WRITE, read=getattr(m, 'READ', None)) for lv, m in
            (('A0', exam_variants_a0), ('B1', exam_variants_b1), ('B2', exam_variants_b2), ('C1', exam_variants_c1), ('C2', exam_variants_c2))}

log = logging.getLogger("seed")


def _tag(qs, tag):
    return [{**q, "grammar_tag": q.get("grammar_tag") or tag} for q in qs]


def build_unit(course: Course, order: int, d: dict) -> Module:
    tag = d["topic"]
    m = Module(course=course, slug=d["slug"], title=d["title"], title_mn=d["title_mn"], description=d["summary"],
               description_mn=d["summary_mn"], grammar_topic=tag, order_index=order, is_published=True)

    l1 = Lesson(slug="rule", title=f"Grammar: {d['title']}", title_mn=f"Дүрэм: {d['title_mn']}", summary=d["summary"],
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

    l2 = Lesson(slug="practice", title=f"Practice: {d['title']}", title_mn=f"Дасгал: {d['title_mn']}",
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
    l3 = Lesson(slug="use-it", title=f"Use it: {d['title']}", title_mn=f"Хэрэглээ: {d['title_mn']}",
                lesson_type=LT.writing, skill=S.writing, order_index=2, estimated_minutes=15, is_published=True)
    l3.content_blocks.append(LessonContent(block_type=B.task_prompt, order_index=0, heading="Your task", body_en=w_en, body_mn=w_mn))
    l3.exercises.append(_exercise("Write", E.writing_task, S.writing, [writing(w_en, w_mn, words, tag)], w_en, w_mn, 0))
    l3.exercises.append(_exercise("Speak", E.speaking_task, S.speaking, [speaking(en, mn) for en, mn in d["speak"]],
                                  "Answer out loud for 30–60 seconds. Use the new grammar.",
                                  "30–60 секунд чангаар хариулна уу. Шинэ дүрмээ ашиглаарай.", 1))

    extra = []
    if d.get("read"):  # optional reading lesson: (title, passage, questions)
        r_title, r_passage, r_qs = d["read"]
        lr = Lesson(slug="read-it", title=f"Reading: {r_title}", title_mn=f"Унших: {d['title_mn']}", lesson_type=LT.reading,
                    skill=S.reading, order_index=3, estimated_minutes=10, is_published=True)
        lr.exercises.append(_exercise(r_title, E.reading_comprehension, S.reading, _tag(r_qs, tag),
                                      "Read the text, then answer the questions.", "Бичвэрийг уншаад асуултуудад хариулна уу.",
                                      passage=r_passage))
        extra.append(lr)
    if d.get("listen"):  # optional listening lesson: (title, transcript, questions)
        li_title, li_script, li_qs = d["listen"]
        ll = Lesson(slug="listen-it", title=f"Listening: {li_title}", title_mn=f"Сонсох: {d['title_mn']}", lesson_type=LT.listening,
                    skill=S.listening, order_index=3 + len(extra), estimated_minutes=10, is_published=True)
        ll.exercises.append(_exercise(li_title, E.listening_comprehension, S.listening, _tag(li_qs, tag),
                                      "Listen to the recording, then answer the questions.", "Бичлэгийг сонсоод асуултуудад хариулна уу.",
                                      audio_transcript=li_script, max_plays=3))
        extra.append(ll)

    l4 = Lesson(slug="unit-check", title=f"Unit check: {d['title']}", title_mn=f"Нэгжийн шалгалт: {d['title_mn']}",
                lesson_type=LT.revision, skill=S.grammar, order_index=3 + len(extra), estimated_minutes=10, pass_score=70, is_published=True)
    l4.exercises.append(_exercise("Unit check", E.mixed_review, S.grammar, _tag(d["check"], tag),
                                  "Answer all questions. You need 70% to finish the unit.",
                                  "Бүх асуултад хариулна уу. Нэгжийг дуусгахын тулд 70% авна."))
    m.lessons.extend([l1, l2, l3, *extra, l4])
    return m


def _strip(q: Question) -> dict:
    return dict(question_type=q.question_type, prompt=q.prompt, prompt_mn=q.prompt_mn, options=q.options,
                correct_answer=q.correct_answer, explanation_en=q.explanation_en, explanation_mn=q.explanation_mn,
                grammar_tag=q.grammar_tag, difficulty=q.difficulty)


def _exam_questions(modules: list[Module], per_module: int, offset: int = 0) -> list[dict]:
    """Take objective questions from each unit's final check (or a legacy module's revision lesson).
    `offset` shifts the picks so every exam version asks a different mix of questions."""
    out = []
    for m in modules:
        last = max(m.lessons, key=lambda l: l.order_index)
        qs = [q for e in last.exercises for q in e.questions if q.question_type not in ("open_writing", "open_speaking")]
        # Spread the picks across the check instead of always taking the first ones.
        step = max(1, len(qs) // per_module)
        if offset and qs:
            import random
            rng = random.Random(f"{m.slug}:{offset}")  # deterministic, so reseeding never changes an exam version
            picks = [qs[i] for i in sorted(rng.sample(range(len(qs)), min(per_module, len(qs))))]
            out.extend(_strip(q) for q in picks)
        else:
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
    nxt = {"A0": "A1", "A1": "A2", "A2": "B1", "B1": "B2", "B2": "C1", "C1": "C2"}.get(level.value)
    title, title_mn = f"{level.value} level-up exam", f"{level.value} түвшин ахих шалгалт"
    if sections:
        four = "reading" in sections
        desc = (("Four parts: grammar, reading, listening and writing." if four else "Three parts: grammar, listening and writing.")
                + " Pass with an average of 70% and at least 50% in every part" + (f" to move up to {nxt}." if nxt else "."))
        desc_mn = (("Дөрвөн хэсэгтэй: дүрэм, унших, сонсгол, бичих." if four else "Гурван хэсэгтэй: дүрэм, сонсгол, бичих.")
                   + " Дунджаар 70%, хэсэг бүрт 50%-иас доошгүй авбал" + (f" {nxt} түвшин нээгдэнэ." if nxt else " түвшнээ дүүргэнэ."))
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
    exam.title, exam.title_mn = title, title_mn
    lesson.title, lesson.title_mn = title, title_mn
    exam.description, exam.description_mn = desc, desc_mn
    lesson.summary, lesson.summary_mn = desc, desc_mn
    lesson.estimated_minutes = 60 if sections else 30

    def build_variant(v: int):
        """The exercises of exam version v. Version 1 is the original exam; 2-10 use other questions and recordings."""
        gq = grammar_qs if v == 1 else _exam_questions(content, per_module, offset=v - 1)
        ex_list = [(Exercise(title="Part 1 · Grammar" if sections else title, exercise_type=E.mixed_review, skill=S.grammar, order_index=0,
                             instructions_en="Answer every question." + ("" if sections else " You need 70% to pass. You can retake the exam."),
                             instructions_mn="Бүх асуултад хариулна уу." + ("" if sections else " Тэнцэхийн тулд 70% авна. Дахин өгөх боломжтой.")),
                    gq)]
        if sections:
            if v == 1:
                li = sections["listening"]
                rd = sections.get("reading")
                w_en, w_mn, words = sections["writing"]
            else:
                topic, topic_mn, script, lqs = VARIANTS[level.value]["listen"][v - 2]
                li = dict(title=f"Listening: {topic}", title_mn=f"Сонсгол: {topic_mn}", transcript=script, questions=lqs)
                rd = None
                has_read = bool(VARIANTS[level.value].get("read"))
                li["title"] = f"Part {3 if has_read else 2} · {li['title']}"
                li["title_mn"] = f"{3 if has_read else 2}-р хэсэг · {li['title_mn']}"
                if has_read:
                    r_topic, r_topic_mn, r_text, r_qs = VARIANTS[level.value]["read"][v - 2]
                    rd = dict(title=f"Part 2 · Reading: {r_topic}", title_mn=f"2-р хэсэг · Унших: {r_topic_mn}", passage=r_text, questions=r_qs)
                w_en, w_mn, words = VARIANTS[level.value]["write"][v - 2]
            n = 1
            if rd:
                ex_list.append((Exercise(title=rd["title"], exercise_type=E.reading_comprehension, skill=S.reading, order_index=n,
                                         instructions_en="Read the text, then answer the questions.",
                                         instructions_mn="Бичвэрийг уншаад асуултуудад хариулна уу.", passage=rd["passage"]), rd["questions"]))
                n += 1
            ex_list.append((Exercise(title=li["title"], exercise_type=E.listening_comprehension, skill=S.listening, order_index=n,
                                     instructions_en="Listen to the recording (you can play it twice), then answer the questions.",
                                     instructions_mn="Бичлэгийг сонсоод (2 удаа сонсох боломжтой) асуултуудад хариулна уу.",
                                     audio_transcript=li["transcript"], max_plays=2), li["questions"]))
            ex_list.append((Exercise(title=f"Part {n + 2} · Writing", exercise_type=E.writing_task, skill=S.writing, order_index=n + 1,
                                     instructions_en=w_en, instructions_mn=w_mn), [writing(w_en, w_mn, words)]))
        return ex_list

    # Exercises that existed before versions were introduced are version 1.
    for e in lesson.exercises:
        if e.variant is None:
            e.variant = 1
    qids = [q.id for e in lesson.exercises for q in e.questions]
    used = qids and db.scalar(select(Answer.id).where(Answer.question_id.in_(qids)).limit(1))
    v1 = build_variant(1)
    expected = sum(len(qs) for _, qs in v1)
    have_v1 = [e for e in lesson.exercises if e.variant == 1]
    if not used and (sum(len(e.questions) for e in have_v1) != expected or len(have_v1) != len(v1)):
        for e in have_v1:
            lesson.exercises.remove(e)
        db.flush()
        for ex, qs in v1:
            ex.variant = 1
            _add_questions(ex, qs)
            lesson.exercises.append(ex)
        log.info("built level exam %s version 1: %d parts, %d questions", level.value, len(v1), expected)
    # Versions 2-10 are added only when missing, so existing students' attempts are never touched.
    # An exam nobody has taken yet may be rebuilt when its structure changed (for example a reading part was added).
    if not used:
        for v in range(2, EXAM_VERSIONS + 1):
            have = [e for e in lesson.exercises if e.variant == v]
            if have and len(have) != len(build_variant(v)):
                for e in have:
                    lesson.exercises.remove(e)
        db.flush()
    present = {e.variant for e in lesson.exercises}
    for v in range(2, EXAM_VERSIONS + 1):
        if v in present or (sections and level.value not in VARIANTS):
            continue
        for ex, qs in build_variant(v):
            ex.variant = v
            _add_questions(ex, qs)
            lesson.exercises.append(ex)
        log.info("built level exam %s version %d", level.value, v)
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
