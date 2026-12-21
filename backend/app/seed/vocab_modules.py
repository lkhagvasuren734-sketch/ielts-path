"""Vocabulary modules: every theme of the B1 Cambridge-based word list becomes a module inside the course.

A module has three lessons: the words (meanings, examples and a quick check), practice (meaning and gap-fill)
and a check (70% to pass). The words stay linked to the module (Vocabulary.module_id), so a student can
go from a word to its lesson. Exercises are built from the word rows, so they always match the dictionary.
The module is added once; it sits after the grammar units and before the level exam.
"""
import logging
import random
import re

from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.models import Course, LessonContent, Module, Vocabulary
from app.models.enums import CEFRLevel
from app.models.enums import ContentBlockType as B
from app.models.enums import ExerciseType as E
from app.models.enums import LessonType as LT
from app.models.enums import Skill as S
from app.seed.builder import _exercise
from app.seed.builder import gap as G
from app.seed.builder import mcq as M
from app.seed.vocab_a0 import TITLES as TITLES_A0
from app.seed.vocab_cambridge_a1 import TITLES as TITLES_A1
from app.seed.vocab_cambridge_a2 import TITLES as TITLES_A2
from app.seed.vocab_cambridge_b1 import TITLES as TITLES_B1
from app.seed.vocab_cambridge_b2 import TITLES as TITLES_B2
from app.seed.vocab_cambridge_c1 import TITLES as TITLES_C1
from app.seed.vocab_cambridge_c2 import TITLES as TITLES_C2
from app.services.levels import LEVEL_EXAM_SLUG

log = logging.getLogger("seed")

# Earlier themes written for the level map belong to the module with the same subject.
B1_THEME_MAP = {
    "education": ["education_study"], "entertainment_media": ["media_news"], "environment": ["environment"],
    "health": ["health_lifestyle"], "feelings_opinions": ["feelings_emotions", "relationships"], "work_jobs": ["work_career"],
    "technology": ["technology_future"], "travel": ["travel_tourism"], "shopping_money": ["money_economy"],
    "home": [], "places": [], "sport_hobbies": [], "food_clothes": [],
}
B2_THEME_MAP = {k: [] for k in TITLES_B2}
B2_THEME_MAP["technology_media"] = []
A1_THEME_MAP = {"animals": [], "body_health": [], "family_people": ["family"], "food_drink": ["food_drink"], "home_things": ["home"],
                "clothes_colours": ["clothes"], "school_classroom": ["classroom"], "sport_play": ["hobbies"], "places_directions": ["town_places"],
                "transport_weather": ["transport", "weather"], "time_routine": ["months_seasons", "daily_routine"], "jobs_describing": ["jobs", "opposites"]}
A2_THEME_MAP = {"animals_nature": ["weather_nature"], "body_health": ["health_body"], "food_kitchen": ["food_restaurant"], "home_objects": ["home_city"],
                "school_study": [], "sport_leisure": ["free_time"], "clothes_materials": [], "places_travel": ["travel_transport"], "work_jobs": ["work_jobs"],
                "time_dates": [], "shopping_tech_misc": ["shopping_money", "technology"], "people_describing": ["describing_people"]}
# (course slug, level, theme key -> older theme names to include, titles)
C1_THEME_MAP = {k: [] for k in TITLES_C1}
C2_THEME_MAP = {k: [] for k in TITLES_C2}
A0_THEME_MAP = {k: [] for k in TITLES_A0}
LEVEL_MODULES = [("general-a0", CEFRLevel.A0, A0_THEME_MAP, TITLES_A0), ("general-a1", CEFRLevel.A1, A1_THEME_MAP, TITLES_A1), ("general-a2", CEFRLevel.A2, A2_THEME_MAP, TITLES_A2), ("general-b1", CEFRLevel.B1, B1_THEME_MAP, TITLES_B1), ("general-b2", CEFRLevel.B2, B2_THEME_MAP, TITLES_B2),
                ("general-c1", CEFRLevel.C1, C1_THEME_MAP, TITLES_C1), ("general-c2", CEFRLevel.C2, C2_THEME_MAP, TITLES_C2)]


def _blank(example: str, word: str) -> str | None:
    pat = re.compile(r"\b" + re.escape(word) + r"\b", re.IGNORECASE)
    return pat.sub("___", example, count=1) if pat.search(example or "") else None


def _questions(rows: list[Vocabulary], rng: random.Random):
    meaning, gaps = [], []
    for v in rows:
        # distractors: other words' meanings, never the same meaning twice (two words can share one: merely / solely = "only")
        def _other(same_pos: bool) -> list[str]:
            return list(dict.fromkeys(o.definition_en for o in rows if o.id != v.id and (o.part_of_speech == v.part_of_speech or not same_pos)
                                      and o.definition_en.strip().lower() != v.definition_en.strip().lower()))
        others = _other(True) or _other(False)
        opts = rng.sample(others, min(2, len(others))) + [v.definition_en]
        rng.shuffle(opts)
        meaning.append(M(f"What does “{v.word}” mean?", opts, v.definition_en, f"{v.word}: {v.definition_en} ({v.definition_mn})",
                         v.definition_mn or "", tag="vocabulary"))
        sent = _blank(v.example_sentence, v.word)
        if sent:
            gaps.append(G(f"{sent}  ({v.definition_mn})", [v.word], f"{v.word} — {v.definition_en}", v.definition_mn or "", tag="vocabulary"))
    return meaning, gaps


def build_vocab_module(course: Course, order: int, key: str, rows: list[Vocabulary], titles: dict) -> Module:
    title, title_mn = titles[key]
    m = Module(course=course, slug=f"vocab-{key}", title=f"Vocabulary: {title}", title_mn=f"Үгсийн сан: {title_mn}",
               description=f"{len(rows)} key words for {title.lower()}, with meanings, examples and practice.",
               description_mn=f"{title_mn}: {len(rows)} гол үг, тайлбар, жишээ, дасгал.", grammar_topic=f"vocab_{key}",
               order_index=order, is_published=True)
    rng = random.Random(key)
    meaning, gaps = _questions(rows, rng)

    l1 = Lesson_(slug="words", title=f"Words: {title}", title_mn=f"Үгс: {title_mn}", order=0, minutes=15, lt=LT.vocabulary, skill=S.vocabulary)
    blocks = [LessonContent(block_type=B.text, heading="How to learn these words",
                            body_en="Read each word, say it aloud and read the example. Then make your own sentence with three of the words.",
                            body_mn="Үг бүрийг уншаад, чангаар хэлж, жишээг нь уншина уу. Дараа нь гурван үгээр өөрийн өгүүлбэр зохионо уу."),
              LessonContent(block_type=B.vocabulary_list, heading="Key words", data={"items": [v.word for v in rows]}),
              LessonContent(block_type=B.example, heading="Meanings and examples", data={"items": [
                  {"en": f"{v.word} {v.pronunciation_ipa or ''} — {v.definition_en}. “{v.example_sentence}”", "mn": v.definition_mn or ""} for v in rows]})]
    for i, b in enumerate(blocks):
        b.order_index = i
        l1.content_blocks.append(b)
    l1.exercises.append(_exercise("Quick check", E.vocabulary_practice, S.vocabulary, meaning[:3], "Choose the correct meaning.", "Зөв утгыг сонгоно уу."))

    l2 = Lesson_(slug="practice", title=f"Practice: {title}", title_mn=f"Дасгал: {title_mn}", order=1, minutes=12, lt=LT.vocabulary, skill=S.vocabulary)
    l2.exercises.append(_exercise("Match the meaning", E.vocabulary_practice, S.vocabulary, meaning[3:11], "Choose the correct meaning.", "Зөв утгыг сонгоно уу.", 0))
    l2.exercises.append(_exercise("Complete the sentences", E.sentence_completion, S.vocabulary, gaps[:8], "Write the missing word.", "Дутуу үгийг бичнэ үү.", 1))

    check = meaning[11:] + gaps[8:]
    l3 = Lesson_(slug="check", title=f"Check: {title}", title_mn=f"Шалгалт: {title_mn}", order=2, minutes=10, lt=LT.revision, skill=S.vocabulary, pass_score=70)
    l3.exercises.append(_exercise("Word check", E.mixed_review, S.vocabulary, check[:12] or meaning[:8], "Answer all questions. You need 70% to finish.",
                                  "Бүх асуултад хариулна уу. Дуусгахын тулд 70% авна."))
    m.lessons.extend([l1, l2, l3])
    return m


def Lesson_(slug, title, title_mn, order, minutes, lt, skill, pass_score=None):
    from app.models import Lesson
    kw = {"pass_score": pass_score} if pass_score else {}
    return Lesson(slug=slug, title=title, title_mn=title_mn, lesson_type=lt, skill=skill, order_index=order,
                  estimated_minutes=minutes, is_published=True, **kw)


def seed_vocab_modules(db: Session) -> None:
    added = 0
    for slug, level, themes, titles in LEVEL_MODULES:
        course = db.scalar(select(Course).where(Course.slug == slug))
        if course is None:
            continue
        by_slug = {m.slug: m for m in course.modules}
        grammar = [m for m in course.modules if m.slug != LEVEL_EXAM_SLUG and not m.slug.startswith("vocab-")]
        pos = len(grammar)
        for key, old in themes.items():
            rows = list(db.scalars(select(Vocabulary).where(Vocabulary.cefr_level == level, Vocabulary.topic.in_([key, *old]))
                                   .order_by(Vocabulary.word)))
            m = by_slug.get(f"vocab-{key}")
            if m is None and len(rows) >= 12:
                m = build_vocab_module(course, pos, key, rows, titles)
                db.add(m)
                by_slug[m.slug] = m
                added += 1
            if m is not None:
                m.order_index = pos
                pos += 1
                db.flush()
                db.execute(update(Vocabulary).where(Vocabulary.id.in_([v.id for v in rows])).values(module_id=m.id))
        exam = by_slug.get(LEVEL_EXAM_SLUG)
        if exam is not None:
            exam.order_index = pos
    log.info("vocabulary modules added: %d", added)
