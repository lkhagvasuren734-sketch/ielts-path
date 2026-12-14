"""Helpers that turn compact module definitions into the standard 6-lesson module structure:

1 Grammar explanation -> 2 Grammar exercises -> 3 Writing -> 4 Listening -> 5 Speaking -> 6 Revision & assessment
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Course, Exercise, Lesson, LessonContent, Module, Question, Vocabulary
from app.models.enums import CEFRLevel, ContentBlockType as B, ExerciseType as E, LessonType as LT
from app.models.enums import QuestionType as Q, Skill as S, Track


def mcq(prompt, options, answer, expl="", expl_mn="", tag=None, prompt_mn=None, difficulty=2):
    keys = "abcdefgh"
    return dict(question_type=Q.mcq, prompt=prompt, prompt_mn=prompt_mn,
                options=[{"key": keys[i], "text": t} for i, t in enumerate(options)],
                correct_answer={"key": keys[options.index(answer)]}, explanation_en=expl, explanation_mn=expl_mn,
                grammar_tag=tag, difficulty=difficulty)


def gap(prompt, accepted, expl="", expl_mn="", tag=None, qtype=Q.gap_fill, difficulty=2):
    accepted = [accepted] if isinstance(accepted, str) else accepted
    return dict(question_type=qtype, prompt=prompt, correct_answer={"accepted": accepted},
                explanation_en=expl, explanation_mn=expl_mn, grammar_tag=tag, difficulty=difficulty)


def fix(prompt, accepted, expl="", expl_mn="", tag=None):
    return gap(prompt, accepted, expl, expl_mn, tag, qtype=Q.error_correction, difficulty=3)


def transform(prompt, accepted, expl="", expl_mn="", tag=None):
    return gap(prompt, accepted, expl, expl_mn, tag, qtype=Q.transformation, difficulty=3)


def tfng(prompt, answer, expl="", expl_mn=""):
    opts = ["True", "False", "Not Given"]
    q = mcq(prompt, opts, answer, expl, expl_mn)
    q["question_type"] = Q.true_false_not_given
    return q


def writing(prompt, prompt_mn=None, min_words=30, tag=None):
    return dict(question_type=Q.open_writing, prompt=prompt, prompt_mn=prompt_mn, min_words=min_words,
                grammar_tag=tag, points=1)


def speaking(prompt, prompt_mn=None):
    return dict(question_type=Q.open_speaking, prompt=prompt, prompt_mn=prompt_mn, points=1)


def _add_questions(ex: Exercise, questions: list[dict]):
    for i, q in enumerate(questions):
        q = {"points": 1, "difficulty": 2, **q}
        ex.questions.append(Question(order_index=i, **q))


def _exercise(title, etype, skill, questions, instr_en=None, instr_mn=None, order=0, **kw) -> Exercise:
    ex = Exercise(title=title, exercise_type=etype, skill=skill, instructions_en=instr_en, instructions_mn=instr_mn,
                  order_index=order, **kw)
    _add_questions(ex, questions)
    return ex


def build_module(db: Session, course: Course, order: int, d: dict, free_first_lesson: bool = False) -> Module:
    """d keys: slug, title, title_mn, topic, summary, summary_mn, rules[(heading, en, mn)], examples[(en, mn)],
    mistakes[(wrong, right, why_en, why_mn)], tips[(en, mn)], exercises{mcq, completion, correction, transformation},
    writing{title, prompt, prompt_mn, min_words, tasks[...]}, listening{title, transcript, questions},
    speaking{title, prompts[(en, mn)]}, revision[...], vocab[...] """
    m = Module(course=course, slug=d["slug"], title=d["title"], title_mn=d.get("title_mn"),
               description=d.get("summary"), description_mn=d.get("summary_mn"), grammar_topic=d.get("topic"),
               order_index=order, is_published=True)
    db.add(m)
    tag = d.get("topic")

    # Lesson 1: grammar explanation
    l1 = Lesson(slug="grammar-explanation", title=f"{d['title']}: the rule", title_mn=f"{d.get('title_mn')}: дүрэм",
                summary=d.get("summary"), summary_mn=d.get("summary_mn"), lesson_type=LT.grammar_explanation,
                skill=S.grammar, order_index=0, estimated_minutes=15, is_premium=not free_first_lesson,
                is_published=True)
    i = 0
    for heading, en, mn in d["rules"]:
        l1.content_blocks.append(LessonContent(block_type=B.rule, order_index=i, heading=heading, body_en=en, body_mn=mn)); i += 1
    l1.content_blocks.append(LessonContent(block_type=B.example, order_index=i, heading="Examples",
                                           data={"items": [{"en": en, "mn": mn} for en, mn in d["examples"]]})); i += 1
    l1.content_blocks.append(LessonContent(block_type=B.common_mistake, order_index=i, heading="Common mistakes",
                                           data={"items": [{"wrong": w, "right": r, "why_en": we, "why_mn": wm}
                                                           for w, r, we, wm in d["mistakes"]]})); i += 1
    for en, mn in d.get("tips", []):
        l1.content_blocks.append(LessonContent(block_type=B.tip, order_index=i, body_en=en, body_mn=mn)); i += 1
    check = d["exercises"]["mcq"][:2]
    l1.exercises.append(_exercise("Quick check", E.multiple_choice, S.grammar, [{**q, "grammar_tag": q.get("grammar_tag") or tag} for q in check],
                                  "Choose the correct answer.", "Зөв хариултыг сонгоно уу."))
    m.lessons.append(l1)

    # Lesson 2: grammar exercises
    ex = d["exercises"]
    l2 = Lesson(slug="grammar-exercises", title=f"{d['title']}: practice", title_mn=f"{d.get('title_mn')}: дасгал",
                lesson_type=LT.grammar_exercises, skill=S.grammar, order_index=1, estimated_minutes=10, is_published=True)
    blocks = [
        ("Multiple choice", E.multiple_choice, ex["mcq"], "Choose the correct answer.", "Зөв хариултыг сонгоно уу."),
        ("Sentence completion", E.sentence_completion, ex["completion"], "Complete the sentence with the correct form.",
         "Өгүүлбэрийг зөв хэлбэрээр гүйцээнэ үү."),
        ("Error correction", E.error_correction, ex["correction"], "Rewrite the sentence correctly.",
         "Алдаатай өгүүлбэрийг зөв болгож бичнэ үү."),
        ("Sentence transformation", E.sentence_transformation, ex.get("transformation", []),
         "Rewrite the sentence as instructed.", "Зааврын дагуу өгүүлбэрийг хувиргаж бичнэ үү."),
    ]
    for o, (title, et, qs, ie, im) in enumerate(b for b in blocks if b[2]):
        l2.exercises.append(_exercise(title, et, S.grammar, [{**q, "grammar_tag": q.get("grammar_tag") or tag} for q in qs], ie, im, o))
    m.lessons.append(l2)

    # Lesson 3: writing
    w = d["writing"]
    l3 = Lesson(slug="writing-practice", title=w["title"], title_mn=w.get("title_mn"), lesson_type=LT.writing,
                skill=S.writing, order_index=2, estimated_minutes=15, is_published=True)
    if w.get("model"):
        l3.content_blocks.append(LessonContent(block_type=B.example, order_index=0, heading="Model answer",
                                               body_en=w["model"], body_mn=w.get("model_mn")))
    l3.content_blocks.append(LessonContent(block_type=B.task_prompt, order_index=1, heading="Your task",
                                           body_en=w["prompt"], body_mn=w.get("prompt_mn")))
    l3.exercises.append(_exercise("Writing task", E.writing_task, S.writing,
                                  [writing(t["prompt"], t.get("prompt_mn"), t.get("min_words", 20), tag) for t in w["tasks"]],
                                  w["prompt"], w.get("prompt_mn")))
    m.lessons.append(l3)

    # Lesson 4: listening
    li = d["listening"]
    l4 = Lesson(slug="listening-practice", title=li["title"], title_mn=li.get("title_mn"), lesson_type=LT.listening,
                skill=S.listening, order_index=3, estimated_minutes=10, is_published=True)
    l4.exercises.append(_exercise(li["title"], E.listening_comprehension, S.listening, li["questions"],
                                  "Listen to the recording, then answer the questions.",
                                  "Бичлэгийг сонсоод асуултуудад хариулна уу.",
                                  audio_url=li.get("audio_url"), audio_transcript=li["transcript"], max_plays=3,
                                  data={"voices": li.get("voices")}))
    m.lessons.append(l4)

    # Lesson 5: speaking
    sp = d["speaking"]
    l5 = Lesson(slug="speaking-practice", title=sp["title"], title_mn=sp.get("title_mn"), lesson_type=LT.speaking,
                skill=S.speaking, order_index=4, estimated_minutes=10, is_published=True)
    if sp.get("pronunciation"):
        l5.content_blocks.append(LessonContent(block_type=B.tip, order_index=0, heading="Pronunciation",
                                               body_en=sp["pronunciation"][0], body_mn=sp["pronunciation"][1]))
    l5.exercises.append(_exercise("Speak", E.speaking_task, S.speaking, [speaking(en, mn) for en, mn in sp["prompts"]],
                                  "Record your answer. Speak for 30–60 seconds.",
                                  "Хариултаа бичүүлнэ үү. 30–60 секунд ярина уу."))
    m.lessons.append(l5)

    # Lesson 6: revision & assessment
    l6 = Lesson(slug="revision", title=f"{d['title']}: review and check", title_mn=f"{d.get('title_mn')}: давтлага ба шалгалт",
                lesson_type=LT.revision, skill=S.grammar, order_index=5, estimated_minutes=10, is_published=True)
    l6.exercises.append(_exercise("Module check", E.mixed_review, S.grammar,
                                  [{**q, "grammar_tag": q.get("grammar_tag") or tag} for q in d["revision"]],
                                  "Answer all questions. You need 70% to complete the module.",
                                  "Бүх асуултад хариулна уу. Модулийг дуусгахын тулд 70% авах шаардлагатай."))
    m.lessons.append(l6)

    for v in d.get("vocab", []):
        add_vocab(db, v, course.cefr_level, module=m)
    return m


def add_vocab(db: Session, v: tuple, level: CEFRLevel, module: Module | None = None, topic: str | None = None,
              academic: bool = False, per_level: bool = False):
    word, pos, def_en, def_mn, example, ipa = v
    db.flush()  # a word may appear in more than one list
    q = select(Vocabulary.id).where(Vocabulary.word == word, Vocabulary.part_of_speech == pos)
    if per_level:  # Pre-A1 repeats a few very basic words that A1 also lists, so each level has its own row
        q = q.where(Vocabulary.cefr_level == level)
    if db.scalar(q):
        return
    db.add(Vocabulary(word=word, part_of_speech=pos, cefr_level=level, definition_en=def_en, definition_mn=def_mn,
                      example_sentence=example, pronunciation_ipa=ipa, module=module, topic=topic,
                      is_academic=academic))
