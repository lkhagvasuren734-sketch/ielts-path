"""Builds the parts of a level-up exam version. Five skills, 20% each when all are present (see services.level_exam):
grammar and vocabulary (an independent bank, never course practice questions), reading, listening, writing and speaking."""
import random
import re

from app.models import Exercise
from app.models.enums import ExerciseType as E
from app.models.enums import Skill as S
from app.seed.builder import fix, gap, mcq, speaking, writing
from app.seed.exam_bank_grammar import BANK, TAGS
from app.seed.exam_bank_sections import LISTENING, READING, SPEAKING, SPEAKING_WORDS, WRITING
from app.seed.exam_sections import SECTIONS

GRAMMAR_ITEMS = 24


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).strip()


def grammar_questions(level: str, version: int, avoid: set[str]) -> list[dict]:
    pool = [(i, it) for i, it in enumerate(BANK[level]) if norm(it[1]) not in avoid]
    rng = random.Random(f"grammar:{level}:{version}")
    out = []
    for n, (idx, it) in enumerate(rng.sample(pool, min(GRAMMAR_ITEMS, len(pool)))):
        kind, prompt = it[0], it[1]
        tag = TAGS.get(level, {}).get(idx)
        if kind == "m":
            options = [it[2], it[3], it[4]]
            random.Random(f"opt:{level}:{version}:{n}").shuffle(options)
            out.append(mcq(prompt, options, it[2], tag=tag))
        elif kind == "g":
            out.append(gap(prompt, it[2].split("|"), tag=tag))
        else:
            out.append(fix(prompt, it[2].split("|"), tag=tag))
    return out


def course_prompts(course) -> set[str]:
    """Every question prompt of the course's lessons except the level exam itself."""
    from app.services.levels import LEVEL_EXAM_SLUG
    return {norm(q.prompt) for m in course.modules if m.slug != LEVEL_EXAM_SLUG for l in m.lessons for e in l.exercises for q in e.questions}


def _dedupe(questions: list[dict], avoid: set[str], lead: str) -> list[dict]:
    """A reading or listening question that happens to share its wording with a course question gets a lead-in, so it is not the same item."""
    for q in questions:
        if norm(q["prompt"]) in avoid:
            q["prompt"] = lead + q["prompt"][0].lower() + q["prompt"][1:]
    return questions


def _mn(en: str, mn: str) -> dict:
    return {"instructions_en": en, "instructions_mn": mn}


def _pick(items: list, version: int):
    return items[(version - 1) % len(items)]


def variant_parts(level: str, version: int, avoid: set[str], variants: dict) -> list[tuple[Exercise, list[dict]]]:
    """[(Exercise, questions)] for one exam version, in exam order."""
    sec = SECTIONS.get(level, {})
    var = variants.get(level) or {}
    parts: list[tuple[str, str, str, str, dict, list[dict]]] = []  # (kind, title, title_mn, ..)
    out: list[tuple[Exercise, list[dict]]] = []
    n = 1

    def add(ex: Exercise, qs: list[dict]):
        nonlocal n
        ex.order_index, ex.data = n - 1, {"form": 2}
        out.append((ex, qs))
        n += 1

    add(Exercise(title=f"Part {n} · Grammar and vocabulary", exercise_type=E.mixed_review, skill=S.grammar,
                 **_mn("Answer every question. These questions are not from the course practice.", "Бүх асуултад хариулна уу. Эдгээр асуулт нь хичээлийн дасгалаас авсан биш."),
                 ), grammar_questions(level, version, avoid))

    # reading
    if level == "A0":
        rd = sec["reading"] if version == 1 else None
        if rd is None:
            t, tm, text, qs = var["read"][version - 2]
            rd = dict(title=f"Reading: {t}", title_mn=f"Унших: {tm}", passage=text, questions=qs)
    else:
        t, tm, text, qs = _pick(READING[level], version)
        rd = dict(title=f"Reading: {t}", title_mn=f"Унших: {tm}", passage=text, questions=qs)
    title = rd["title"].split("· ", 1)[-1]
    add(Exercise(title=f"Part {n} · {title}", exercise_type=E.reading_comprehension, skill=S.reading, passage=rd["passage"],
                 **_mn("Read the text, then answer the questions.", "Бичвэрийг уншаад асуултуудад хариулна уу.")),
        _dedupe(list(map(dict, rd["questions"])), avoid, "According to the text, "))

    # listening
    if level in LISTENING:
        t, tm, script, qs = _pick(LISTENING[level], version)
        li = dict(title=f"Listening: {t}", transcript=script, questions=qs)
    elif version == 1:
        li = dict(title=sec["listening"]["title"].split("· ", 1)[-1], transcript=sec["listening"]["transcript"], questions=sec["listening"]["questions"])
    else:
        t, tm, script, qs = var["listen"][version - 2]
        li = dict(title=f"Listening: {t}", transcript=script, questions=qs)
    add(Exercise(title=f"Part {n} · {li['title'].split('· ', 1)[-1]}", exercise_type=E.listening_comprehension, skill=S.listening,
                 audio_transcript=li["transcript"], max_plays=2,
                 **_mn("Listen to the recording (you can play it twice), then answer the questions.",
                       "Бичлэгийг сонсоод (2 удаа сонсох боломжтой) асуултуудад хариулна уу.")),
        _dedupe(list(map(dict, li["questions"])), avoid, "According to the recording, "))

    # writing
    if level in WRITING:
        w_en, w_mn, words = _pick(WRITING[level], version)
    elif version == 1:
        w_en, w_mn, words = sec["writing"]
    else:
        w_en, w_mn, words = var["write"][version - 2]
    for prefix in ("Part 3 · Writing. ", "Part 4 · Writing. "):
        w_en = w_en.replace(prefix, "")
    w_mn = re.sub(r"^\d-р хэсэг · Бичих\. ", "", w_mn)
    add(Exercise(title=f"Part {n} · Writing", exercise_type=E.writing_task, skill=S.writing, **_mn(w_en, w_mn)), [writing(w_en, w_mn, words)])

    # speaking
    q1, q2, long_turn = _pick(SPEAKING[level], version)
    short, long = SPEAKING_WORDS[level]
    add(Exercise(title=f"Part {n} · Speaking", exercise_type=E.speaking_task, skill=S.speaking,
                 **_mn("Answer each question aloud (or type your answer if you cannot record). Speak for at least the time shown; give reasons and examples.",
                       "Асуулт бүрт дуугаар хариул (бичлэг хийж чадахгүй бол бичиж болно). Шалтгаан, жишээтэй хариул.")),
        [dict(speaking(q1), min_words=short), dict(speaking(q2), min_words=short), dict(speaking(long_turn), min_words=long)])
    return out
