"""Seed reference data and sample content. Idempotent: existing courses/assessments are skipped.

Usage:
    python -m app.seed.run                    # plans, settings, curriculum, placement test, vocabulary
    ADMIN_EMAIL=... ADMIN_PASSWORD=... python -m app.seed.run --admin   # also create/upgrade an admin account
"""
import argparse
import logging
import os
import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.logging import log_extra
from app.core.security import hash_password
from app.services.access import RETIRED_PLANS, SIX_MONTH_PLANS, six_month_price
from app.db.session import SessionLocal
from app.models import (
    AppSetting, Assessment, Course, Exercise, Lesson, LessonContent, Module, SubscriptionPlan, User,
)
from app.models.enums import AssessmentKind, CEFRLevel, Role, Track
from app.seed.builder import _add_questions, add_vocab, build_module
from app.seed.vocab_a0 import A0_VOCAB
from app.seed.vocab_a1 import A1_VOCAB
from app.seed.vocab_a2 import A2_VOCAB
from app.seed.vocab_b1 import B1_VOCAB
from app.seed.vocab_cambridge_a1 import CAMBRIDGE_A1
from app.seed.vocab_cambridge_a2 import CAMBRIDGE_A2
from app.seed.vocab_cambridge_b1 import CAMBRIDGE_B1
from app.seed.vocab_cambridge_b2 import CAMBRIDGE_B2
from app.seed.vocab_cambridge_c1 import CAMBRIDGE_C1
from app.seed.vocab_cambridge_c2 import CAMBRIDGE_C2
from app.seed.units import seed_levels
from app.seed.vocab_modules import seed_vocab_modules
from app.seed.content_a import A1_PRESENT_CONTINUOUS, A1_PRESENT_SIMPLE, A1_SENTENCES, A2_COMPARATIVES, A2_PAST_SIMPLE
from app.seed.content_b import B1_CONDITIONALS, B1_PRESENT_PERFECT, B2_COMPLEX_SENTENCES, C1_ADVANCED, C2_NUANCE
from app.seed.content_ielts import ACADEMIC_VOCAB, IELTS_MODULES, PLACEMENT
from app.services.auth import _bootstrap_user, find_user_by_email, revoke_all_sessions
from app.services.settings_store import get_setting, set_setting

log = logging.getLogger("seed")

GENERAL_COURSES = [
    (CEFRLevel.A0, "general-a0", "Pre-A1 Beginner: first steps in English", "Pre-A1 Эхлэгч: англи хэлний анхны алхам",
     "For absolute beginners: greetings, numbers, family, food, daily routine and simple past, with reading, listening, speaking and writing in every unit.",
     "Огт эхлэгчдэд: мэндчилгээ, тоо, гэр бүл, хоол, өдөр тутмын ажил, энгийн өнгөрсөн цаг. Нэгж бүрд унших, сонсох, ярих, бичих хэсэгтэй.", []),
    (CEFRLevel.A1, "general-a1", "A1 Beginner: English foundations", "A1 Анхан шат: Англи хэлний суурь",
     "Basic sentence structures, Present Simple, Present Continuous, basic vocabulary and everyday conversations.",
     "Энгийн өгүүлбэрийн бүтэц, одоо цаг, үндсэн үгсийн сан, өдөр тутмын харилцан яриа.",
     [A1_SENTENCES, A1_PRESENT_SIMPLE, A1_PRESENT_CONTINUOUS]),
    (CEFRLevel.A2, "general-a2", "A2 Elementary", "A2 Анхан дунд шат",
     "Past Simple, future forms, comparatives and superlatives, modal verbs and everyday writing.",
     "Өнгөрсөн цаг, ирээдүй цаг, харьцуулах зэрэг, модаль үйл үг, өдөр тутмын бичвэр.", [A2_PAST_SIMPLE, A2_COMPARATIVES]),
    (CEFRLevel.B1, "general-b1", "B1 Intermediate", "B1 Дунд шат",
     "Present Perfect, passive voice, conditionals, relative clauses, complex sentences and paragraph writing.",
     "Одоо төгссөн цаг, үйлдэгдэхүүн хэв, нөхцөлт өгүүлбэр, тодотгол өгүүлбэр, догол мөр бичих.",
     [B1_PRESENT_PERFECT, B1_CONDITIONALS]),
    (CEFRLevel.B2, "general-b2", "B2 Upper Intermediate", "B2 Дунд дээд шат",
     "Advanced grammar, complex sentence structures, academic vocabulary, essay writing and argument development.",
     "Ахисан түвшний дүрэм, нийлмэл өгүүлбэр, академик үгсийн сан, эссэ бичих, аргумент хөгжүүлэх.", [B2_COMPLEX_SENTENCES]),
    (CEFRLevel.C1, "general-c1", "C1 Advanced", "C1 Ахисан шат",
     "Advanced academic vocabulary, complex grammatical structures, critical reading, advanced essays and academic discussion.",
     "Ахисан академик үгсийн сан, нарийн бүтэцтэй дүрэм, шүүмжлэлт унших, эссэ, академик хэлэлцүүлэг.", [C1_ADVANCED]),
    (CEFRLevel.C2, "general-c2", "C2 Proficient", "C2 Төгс эзэмшсэн шат",
     "Nuanced vocabulary, advanced writing and speaking, idiomatic language and sophisticated argumentation.",
     "Нарийн утгатай үгс, ахисан бичих ба ярих, хэлц үг, боловсронгуй аргументчилал.", [C2_NUANCE]),
]


PLAN_ROWS = [
    ("a1a2", "A0 to A2 levels", "A0-A2 түвшин", 19900), ("b1", "B1 level", "B1 түвшин", 29900),
    ("b2", "B2 level", "B2 түвшин", 29900), ("c1", "C1 level", "C1 түвшин", 39900), ("c2", "C2 level", "C2 түвшин", 39900),
    ("ielts", "IELTS (Practice + Tests)", "IELTS (дасгал + тест)", 49900), ("b2plus", "B1+ bundle (B1, B2, C1, C2, IELTS)", "B1+ багц (B1, B2, C1, C2, IELTS)", 69900),
    ("a1a2_6m", "A0 to A2 · 6 months", "A0-A2 · 6 сар", six_month_price("a1a2_6m")),
    ("b2c2_6m", "B1-C2 · 6 months", "B1-C2 · 6 сар", six_month_price("b2c2_6m")),
]


def seed_plans_and_settings(db: Session) -> None:
    s = get_settings()
    if not db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == "monthly")):
        db.add(SubscriptionPlan(code="monthly", name_en="IELTS PATH Monthly Membership", name_mn="IELTS PATH сарын гишүүнчлэл",
                                price_mnt=s.membership_price_mnt, duration_days=s.membership_days, is_active=True))
    old = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == "b1c2_6m"))
    if old is not None and not db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == "b2c2_6m")):
        # The B1-C2 6-month plan once had the code b1c2_6m. Its code is now b2c2_6m; PLAN_ROWS below sets the name.
        old.code = "b2c2_6m"
        old.price_mnt = six_month_price("b2c2_6m")
        db.flush()  # sessions here don't autoflush: make the new code visible to the lookups below
    for code, en, mn, price in PLAN_ROWS:
        plan = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == code))
        if plan is None:
            db.add(SubscriptionPlan(code=code, name_en=en, name_mn=mn, price_mnt=price, duration_days=180 if code in SIX_MONTH_PLANS else s.membership_days, is_active=True))
        else:  # the price list in PLAN_ROWS is the source of truth: a price change reaches an existing database on the next start
            plan.name_en, plan.name_mn, plan.price_mnt = en, mn, price
            plan.is_active = True
    for plan in db.scalars(select(SubscriptionPlan).where(SubscriptionPlan.code.in_(RETIRED_PLANS))):
        plan.is_active = False
    if db.get(AppSetting, "trial_hours") is None:
        set_setting(db, "trial_hours", s.trial_hours, description="Length of the free trial for new users, in hours")
        set_setting(db, "trial_enabled", s.trial_enabled, description="Give new users a free trial on registration")


def seed_general(db: Session) -> None:
    for order, (level, slug, title, title_mn, desc, desc_mn, modules) in enumerate(GENERAL_COURSES):
        existing = db.scalar(select(Course).where(Course.slug == slug))
        if existing is not None:
            if level == CEFRLevel.A0:
                existing.order_index = -1
            continue
        c = Course(slug=slug, title=title, title_mn=title_mn, description=desc, description_mn=desc_mn,
                   track=Track.general_english, cefr_level=level, order_index=-1 if level == CEFRLevel.A0 else order, is_published=True)
        db.add(c)
        for i, m in enumerate(modules):
            # First lesson of the very first A1 module is free forever (taster after the trial ends).
            build_module(db, c, i, m, free_first_lesson=(level == CEFRLevel.A1 and i == 0))
        db.flush()
        log.info("seeded course %s", slug)


def seed_ielts(db: Session) -> None:
    """Idempotent and additive: new modules/lessons (matched by slug) are added to an existing course."""
    from app.seed.content_ielts_extra import EXTRA_LESSONS
    c = db.scalar(select(Course).where(Course.slug == "ielts-academic"))
    if c is None:
        c = Course(slug="ielts-academic", title="IELTS Academic preparation", title_mn="IELTS Академик бэлтгэл",
                   description="Structured preparation for all four IELTS Academic skills. Recommended from B1 upwards.",
                   description_mn="IELTS Академик шалгалтын дөрвөн чадварын системтэй бэлтгэл. B1 болон түүнээс дээш түвшинд зөвлөнө.",
                   track=Track.ielts_academic, cefr_level=CEFRLevel.B1, order_index=0, is_published=True)
        db.add(c)
        db.flush()
    added = 0
    for mi, md in enumerate(IELTS_MODULES):
        m = db.scalar(select(Module).where(Module.course_id == c.id, Module.slug == md["slug"]))
        if m is None:
            m = Module(course=c, slug=md["slug"], title=md["title"], title_mn=md["title_mn"], description=md["summary"],
                       description_mn=md["summary_mn"], grammar_topic=md["topic"], order_index=mi, is_published=True)
            db.add(m)
            db.flush()
        existing = {l.slug for l in m.lessons}
        for li, ld in enumerate(md["lessons"] + EXTRA_LESSONS.get(md["slug"], [])):
            if ld["slug"] in existing:
                continue
            l = Lesson(slug=ld["slug"], title=ld["title"], title_mn=ld["title_mn"], lesson_type=ld["type"], skill=ld["skill"],
                       order_index=li, estimated_minutes=ld["minutes"], is_published=True)
            for bi, (btype, heading, en, mn, data) in enumerate(ld["blocks"]):
                l.content_blocks.append(LessonContent(block_type=btype, order_index=bi, heading=heading, body_en=en, body_mn=mn, data=data))
            for ei, ed in enumerate(ld["exercises"]):
                ex = Exercise(title=ed["title"], exercise_type=ed["type"], skill=ed["skill"], instructions_en=ed["instr"],
                              instructions_mn=ed.get("instr_mn"), order_index=ei, audio_transcript=ed.get("transcript"),
                              passage=ed.get("passage"), data=ed.get("data"), max_plays=2 if ed.get("transcript") else None)
                _add_questions(ex, ed["questions"])
                l.exercises.append(ex)
            m.lessons.append(l)
            added += 1
    from app.seed.practice_tests import seed_practice_tests
    added += seed_practice_tests(db, c)
    log.info("seeded IELTS course", extra=log_extra(lessons_added=added))


def apply_ielts_figures(db: Session) -> int:
    """The IELTS course is seeded additively, so a map or diagram added to an existing exercise later is copied here."""
    from app.seed.content_ielts_extra import EXTRA_LESSONS
    c = db.scalar(select(Course).where(Course.slug == "ielts-academic"))
    if c is None:
        return 0
    fixed = 0
    for md in IELTS_MODULES:
        for ld in md["lessons"] + EXTRA_LESSONS.get(md["slug"], []):
            for ed in ld["exercises"]:
                svg = (ed.get("data") or {}).get("figure_svg")
                if not svg:
                    continue
                ex = db.scalar(select(Exercise).join(Lesson, Exercise.lesson_id == Lesson.id).join(Module, Lesson.module_id == Module.id)
                               .where(Module.course_id == c.id, Module.slug == md["slug"], Lesson.slug == ld["slug"], Exercise.title == ed["title"]))
                if ex is not None and (ex.data or {}).get("figure_svg") != svg:
                    ex.data = {**(ex.data or {}), "figure_svg": svg}
                    fixed += 1
    return fixed


def seed_placement(db: Session) -> None:
    if db.scalar(select(Assessment.id).where(Assessment.slug == PLACEMENT["slug"])):
        return
    a = Assessment(slug=PLACEMENT["slug"], title=PLACEMENT["title"], title_mn=PLACEMENT["title_mn"],
                   description=PLACEMENT["description"], description_mn=PLACEMENT["description_mn"],
                   kind=AssessmentKind.placement, time_limit_minutes=PLACEMENT["time_limit"], is_published=True)
    for i, sec in enumerate(PLACEMENT["sections"]):
        ex = Exercise(title=sec["title"], exercise_type=sec["type"], skill=sec["skill"], instructions_en=sec["instr"],
                      instructions_mn=sec["instr_mn"], order_index=i, audio_transcript=sec.get("transcript"),
                      max_plays=2 if sec.get("transcript") else None, data={"section": sec["section"]})
        _add_questions(ex, sec["questions"])
        a.exercises.append(ex)
    db.add(a)
    log.info("seeded placement assessment")


def seed_vocab(db: Session) -> None:
    for v in ACADEMIC_VOCAB:
        add_vocab(db, v, CEFRLevel.B2, topic="academic", academic=True)
    for topic, words in A1_VOCAB.items():
        for v in words:
            add_vocab(db, v, CEFRLevel.A1, topic=topic)
    for topic, words in A2_VOCAB.items():
        for v in words:
            add_vocab(db, v, CEFRLevel.A2, topic=topic)
    for topic, words in B1_VOCAB.items():
        for v in words:
            add_vocab(db, v, CEFRLevel.B1, topic=topic)
    for topic, words in CAMBRIDGE_A1.items():
        for v in words:
            add_vocab(db, v, CEFRLevel.A1, topic=topic)
    for topic, words in CAMBRIDGE_A2.items():
        for v in words:
            add_vocab(db, v, CEFRLevel.A2, topic=topic)
    for topic, words in CAMBRIDGE_B1.items():
        for v in words:
            add_vocab(db, v, CEFRLevel.B1, topic=topic)
    for topic, words in CAMBRIDGE_B2.items():
        for v in words:
            add_vocab(db, v, CEFRLevel.B2, topic=topic)
    for topic, words in CAMBRIDGE_C1.items():
        for v in words:
            add_vocab(db, v, CEFRLevel.C1, topic=topic)
    for topic, words in CAMBRIDGE_C2.items():
        for v in words:
            add_vocab(db, v, CEFRLevel.C2, topic=topic)
    # Pre-A1 goes last: it repeats a few basic words that A1 also lists, and the other levels must keep theirs.
    for topic, words in A0_VOCAB.items():
        for v in words:
            add_vocab(db, v, CEFRLevel.A0, topic=topic, per_level=True)


def ensure_admin(db: Session, strict: bool = True) -> None:
    email, password = os.environ.get("ADMIN_EMAIL"), os.environ.get("ADMIN_PASSWORD")
    if not email or not password or len(password) < 12:
        if strict:
            raise SystemExit("Set ADMIN_EMAIL and ADMIN_PASSWORD (min 12 chars) in the environment to create an admin.")
        log.warning("ADMIN_EMAIL/ADMIN_PASSWORD missing or too short (min 12 chars): admin not created")
        return
    user = find_user_by_email(db, email)
    if user is None:
        user = User(id=uuid.uuid4(), email=email.lower(), password_hash=hash_password(password), full_name="Administrator",
                    role=Role.admin, email_verified=True)
        db.add(user)
        db.flush()
        _bootstrap_user(db, user)
    elif user.role != Role.admin:
        if not user.email_verified:
            # Anyone could have signed up with this address: the admin password replaces theirs and signs them out.
            user.password_hash, user.email_verified = hash_password(password), True
            revoke_all_sessions(db, user.id)
        user.role = Role.admin
    log.info("admin ready: %s", email)


def seed_ielts_tests(db) -> None:
    """Practice IELTS tests: add new ones and refresh the content of existing ones (attempts keep their own result snapshot)."""
    from app.models import IeltsTest
    from app.seed.ielts_sets import TESTS
    slugs = {t["slug"] for t in TESTS}
    for old in db.scalars(select(IeltsTest).where(IeltsTest.slug.not_in(slugs))):
        old.is_published = False  # replaced by the timed two-part sets
    for t in TESTS:
        row = db.scalar(select(IeltsTest).where(IeltsTest.slug == t["slug"]))
        if row is None:
            db.add(IeltsTest(**t))
        else:
            for k, v in t.items():
                setattr(row, k, v)
    log.info("ielts tests: %d", len(TESTS))


def _content_hash() -> str:
    """Fingerprint of every seed file (and the admin email), so an unchanged build can skip the seed.
    On a hosted database each statement is a network round trip, and a full pass takes minutes."""
    import hashlib
    from pathlib import Path
    h = hashlib.sha256()
    for f in sorted([*Path(__file__).parent.glob("*.py"), *Path(__file__).parent.glob("*.json")]):
        h.update(f.name.encode())
        h.update(f.read_bytes())
    h.update((os.environ.get("ADMIN_EMAIL") or "").encode())
    return h.hexdigest()


def simplify_low_level_tfng(db: Session) -> int:
    """A0-A2 learners get True/False only: "Not Given" is too hard below B1. Questions whose answer is Not Given
    (none exist at present) are left alone so no key can point at a removed option."""
    from sqlalchemy import text
    r = db.execute(text("""
        UPDATE questions q
        SET options = '[{"key": "a", "text": "True"}, {"key": "b", "text": "False"}]'::jsonb
        FROM exercises e
        JOIN lessons l ON l.id = e.lesson_id
        JOIN modules m ON m.id = l.module_id
        JOIN courses c ON c.id = m.course_id
        WHERE q.exercise_id = e.id AND q.question_type = 'true_false_not_given'
          AND c.slug IN ('general-a0', 'general-a1', 'general-a2')
          AND q.correct_answer->>'key' IN ('a', 'b')
          AND jsonb_array_length(q.options) = 3"""))
    # A0-A1: add the Mongolian word beside each option
    db.execute(text("""
        UPDATE questions q
        SET options = '[{"key": "a", "text": "True (Үнэн)"}, {"key": "b", "text": "False (Худал)"}]'::jsonb
        FROM exercises e
        JOIN lessons l ON l.id = e.lesson_id
        JOIN modules m ON m.id = l.module_id
        JOIN courses c ON c.id = m.course_id
        WHERE q.exercise_id = e.id AND q.question_type = 'true_false_not_given'
          AND c.slug IN ('general-a0', 'general-a1')
          AND q.options->0->>'text' = 'True' AND jsonb_array_length(q.options) = 2"""))
    return r.rowcount or 0


PREFIXES = {  # lesson slug -> (English, Mongolian) label that goes first in the title
    "rule": ("Grammar", "Дүрэм"), "grammar-explanation": ("Grammar", "Дүрэм"),
    "practice": ("Practice", "Дасгал"), "grammar-exercises": ("Practice", "Дасгал"),
    "use-it": ("Use it", "Хэрэглээ"), "unit-check": ("Unit check", "Нэгжийн шалгалт"),
    "words": ("Words", "Үгс"), "check": ("Check", "Шалгалт"),
}


def normalize_lesson_titles(db: Session) -> None:
    """Every unit lists its lessons the same way: the kind first ("Дүрэм: …", "Унших: …"), then the unit topic."""
    from sqlalchemy import text
    for slug, (en, mn) in PREFIXES.items():
        db.execute(text("""
            UPDATE lessons l SET title = :en || ': ' || regexp_replace(m.title, '^Vocabulary: ', ''),
                                 title_mn = CASE WHEN m.title_mn IS NULL THEN l.title_mn
                                                 ELSE :mn || ': ' || regexp_replace(m.title_mn, '^Үгсийн сан: ', '') END
            FROM modules m WHERE m.id = l.module_id AND l.slug = :slug"""), {"en": en, "mn": mn, "slug": slug})


PRACTICE_PREFIXES = {"listening-practice": ("Listening", "Сонсох"), "speaking-practice": ("Speaking", "Ярих"),
                     "writing-practice": ("Writing", "Бичих")}


IELTS_SKILL_MODULES = ("ielts-listening", "ielts-reading", "ielts-writing", "ielts-speaking")


def apply_free_model(db: Session) -> None:
    """Free access = the first lesson of every course (level), and of each skill in IELTS Practice. It only fills gaps, so lessons an admin
    opened or closed later are left alone. The old 24-hour trial is switched off once (an admin can turn it on again)."""
    from app.models import Course
    if db.get(AppSetting, "free_model_v2") is None:
        set_setting(db, "trial_enabled", False, description="Give new users a free trial on registration")
        set_setting(db, "free_model_v2", True, description="Free access is the first lesson of every level")
    for course in db.scalars(select(Course)):
        lessons = [l for m in sorted(course.modules, key=lambda m: m.order_index) if m.is_published
                   for l in sorted(m.lessons, key=lambda l: l.order_index) if l.is_published]
        if lessons and not any(not l.is_premium for l in lessons):
            lessons[0].is_premium = False
    if db.get(AppSetting, "free_ielts_skills_v1") is None:  # once, so an admin can close them again
        ielts = db.scalar(select(Course).where(Course.slug == "ielts-academic"))
        if ielts is not None:
            for m in ielts.modules:
                if m.slug in IELTS_SKILL_MODULES and m.lessons:
                    min(m.lessons, key=lambda l: l.order_index).is_premium = False
            set_setting(db, "free_ielts_skills_v1", True, description="The first IELTS Practice lesson of each skill is free")
    db.commit()


def apply_mongolian_review(db: Session) -> int:
    """Apply the reviewed Mongolian translations (app/seed/mn_review.json: exact old text -> corrected text) to stored content.
    Matches whole column values only, so nothing else is touched. Runs again only when the correction list changes."""
    import hashlib
    import json
    import pathlib
    from sqlalchemy import text
    raw = pathlib.Path(__file__).with_name("mn_review.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if get_setting(db, "mn_review") == digest:
        return 0
    changed = 0
    for u in json.loads(raw):
        if u["t"] not in {"courses", "modules", "lessons", "lesson_content", "questions", "exercises", "vocabulary"}:
            continue  # the list is data, but only these content tables may be written
        sql = f"UPDATE {u['t']} SET {u['c']} = :n WHERE {u['c']} = :o"
        if u.get("w"):
            sql += " AND word = :w"
        changed += db.execute(text(sql), {"n": u["n"], "o": u["o"], "w": u.get("w")}).rowcount or 0
    set_setting(db, "mn_review", digest, description="Fingerprint of the Mongolian review corrections last applied")
    db.commit()
    log.info("mongolian review applied", extra=log_extra(rows=changed))
    return changed


def apply_currency_fix(db: Session) -> int:
    """Lesson prices are in dollars now (app/seed/currency_fix.json, derived from the seed change). Seeding does not rewrite stored
    lessons, so apply the same replacements to them. subs: exact text -> new text in any text/jsonb content column;
    opts / anss: answer options and accepted answers of the question with that prompt. Runs again only when the list changes."""
    import hashlib
    import json
    import pathlib
    from sqlalchemy import text
    from app.seed.name_map import TABLES
    raw = pathlib.Path(__file__).with_name("currency_fix.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if get_setting(db, "currency_fix") == digest:
        return 0
    data = json.loads(raw)
    cols = db.execute(text("""SELECT table_name, column_name, data_type FROM information_schema.columns
        WHERE table_schema = 'public' AND table_name = ANY(:t) AND data_type IN ('text', 'character varying', 'jsonb')
          AND column_name NOT IN ('slug')"""), {"t": list(TABLES)}).all()
    changed = 0
    for table, col, dtype in cols:
        expr = f'"{col}"::text'
        cast = "::jsonb" if dtype == "jsonb" else ""
        for u in data["subs"]:
            # in a jsonb column the text is JSON-escaped, so match and write the escaped form
            o, n = (json.dumps(u["o"], ensure_ascii=False)[1:-1], json.dumps(u["n"], ensure_ascii=False)[1:-1]) if dtype == "jsonb" else (u["o"], u["n"])
            changed += db.execute(text(f'UPDATE "{table}" SET "{col}" = replace({expr}, :o, :n){cast} WHERE {expr} LIKE :l'),
                                  {"o": o, "n": n, "l": "%" + o.replace("%", r"\%").replace("_", r"\_") + "%"}).rowcount or 0
    for u in data["opts"]:
        o = json.dumps({"text": u["o"]}, ensure_ascii=False)[1:-1]
        n = json.dumps({"text": u["n"]}, ensure_ascii=False)[1:-1]
        changed += db.execute(text('UPDATE questions SET options = replace(options::text, :o, :n)::jsonb WHERE prompt = :p AND options::text LIKE :l'),
                              {"o": o, "n": n, "p": u["p"], "l": "%" + o + "%"}).rowcount or 0
    for u in data["anss"]:
        changed += db.execute(text("UPDATE questions SET correct_answer = jsonb_build_object('accepted', CAST(:a AS jsonb)) WHERE prompt = :p AND correct_answer ? 'accepted'"),
                              {"a": json.dumps(u["a"]), "p": u["p"]}).rowcount or 0
    set_setting(db, "currency_fix", digest, description="Fingerprint of the dollar price replacements last applied")
    db.commit()
    log.info("currency fix applied", extra=log_extra(rows=changed))
    return changed


def fix_question_order(db: Session) -> int:
    """Listening questions follow the order of the recording (app.seed.q_order); stored lessons get the same order."""
    from sqlalchemy import select
    from app.models import Module
    from app.seed.listen_apply import _sources
    fixed = 0
    for slug, (_title, script, qs) in _sources().items():
        m = db.scalars(select(Module).where(Module.slug == slug)).first()
        if m is None:
            continue
        for lesson in m.lessons:
            for ex in lesson.exercises:
                if ex.audio_transcript != script:
                    continue
                by_prompt = {q.prompt: q for q in ex.questions}
                for i, q in enumerate(qs):
                    row = by_prompt.get(q["prompt"])
                    if row is not None and row.order_index != i:
                        row.order_index = i
                        fixed += 1
    return fixed


def prefix_practice_titles(db: Session) -> None:
    """Older lessons (slug <skill>-practice) get the same kind-first title as the unit lessons."""
    from sqlalchemy import text
    for slug, (en, mn) in PRACTICE_PREFIXES.items():
        db.execute(text("UPDATE lessons SET title = :p || title WHERE slug = :s AND title NOT LIKE :l"),
                   {"p": f"{en}: ", "s": slug, "l": f"{en}: %"})
        db.execute(text("UPDATE lessons SET title_mn = :p || title_mn WHERE slug = :s AND title_mn IS NOT NULL AND title_mn NOT LIKE :l"),
                   {"p": f"{mn}: ", "s": slug, "l": f"{mn}: %"})


def rename_names_in_database(db: Session) -> int:
    """Seeding does not rewrite existing lessons, so apply the name change (app.seed.name_map) to stored content too.
    Whole words only, in every text / jsonb column of the content tables. Safe to repeat: old names no longer match."""
    from sqlalchemy import text
    from app.seed.name_map import NAMES, PHRASES, TABLES
    pattern = r"\m(" + "|".join(sorted(NAMES, key=len, reverse=True)) + r")\M"
    cols = db.execute(text("""SELECT table_name, column_name, data_type FROM information_schema.columns
        WHERE table_schema = 'public' AND table_name = ANY(:t) AND data_type IN ('text', 'character varying', 'jsonb')
          AND column_name NOT IN ('slug')"""), {"t": list(TABLES)}).all()
    changed = 0
    for table, col, dtype in cols:
        expr = f'"{col}"::text'
        hits = db.execute(text(f'SELECT count(*) FROM "{table}" WHERE {expr} ~ :p'), {"p": pattern}).scalar()
        if not hits:
            continue
        # one pass per name keeps the mapping exact (a regexp_replace cannot look the new name up)
        for old, new in NAMES.items():
            cast = "::jsonb" if dtype == "jsonb" else ""
            db.execute(text(f'UPDATE "{table}" SET "{col}" = regexp_replace({expr}, :o, :n, \'g\'){cast} WHERE {expr} ~ :o'),
                       {"o": rf"\m{old}\M", "n": new})
        changed += hits
    for table, col, dtype in cols:
        expr = f'"{col}"::text'
        cast = "::jsonb" if dtype == "jsonb" else ""
        for old, new in PHRASES:
            n = db.execute(text(f'UPDATE "{table}" SET "{col}" = replace({expr}, :o, :n){cast} WHERE {expr} LIKE :l'),
                           {"o": old, "n": new, "l": f"%{old}%"}).rowcount
            changed += n or 0
    # a question whose options came out with a repeated answer after the place renames: give it three different places
    changed += db.execute(text("""UPDATE questions SET options = '[{"key": "a", "text": "London"}, {"key": "b", "text": "Brighton"}, {"key": "c", "text": "Manchester"}]'::jsonb
        WHERE prompt = 'Where is Emma from?' AND options::text LIKE '%Paris city%'""")).rowcount or 0
    return changed + fix_duplicate_options(db)


SPARE_DISTRACTORS = ["at the same time", "in a different way", "very often", "not at all", "a long time ago", "for a short time"]


def fix_duplicate_options(db: Session) -> int:
    """No multiple-choice question may show the same answer twice: a repeated wrong option becomes a different distractor."""
    from sqlalchemy import select
    from app.models import Question
    fixed = 0
    db.flush()
    db.expire_all()  # raw UPDATEs above bypass the session: never work from stale objects
    for q in db.scalars(select(Question).where(Question.options.is_not(None))):
        opts = q.options
        if not isinstance(opts, list) or not all(isinstance(o, dict) for o in opts):
            continue
        right = (q.correct_answer or {}).get("key")
        seen: set[str] = set()
        new, changed = [], False
        for o in opts:
            t = str(o.get("text", "")).strip().lower()
            if t in seen and o.get("key") != right:
                have = {str(x.get("text", "")).strip().lower() for x in opts}
                spare = next((d for d in SPARE_DISTRACTORS if d not in have), "none of these")
                o = {**o, "text": spare}
                changed = True
            seen.add(t)
            new.append(o)
        if changed:
            q.options = new
            fixed += 1
    return fixed


def run(create_admin: bool = False, force: bool = False) -> None:
    import time
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    started = time.monotonic()

    def stage(name: str) -> None:
        log.info("seed: %s (%.1fs)", name, time.monotonic() - started)

    digest = _content_hash()
    with SessionLocal() as db:
        row = db.get(AppSetting, "seed_hash")
        if not force and not create_admin and row is not None and (row.value or {}).get("value") == digest:
            stage("content unchanged, nothing to do")
            return
        # The V5 branch must never trigger the broad legacy content re-seed on an
        # existing audio-bearing database, even if a seed-file digest has changed.
        # V5 text-only updates are a separate transactional, fingerprint-checked command.
        from app.models import ExerciseAudio, IeltsAudio, IeltsTest, SpeechClip
        protected = any(db.scalar(select(model.id).limit(1)) is not None
                        for model in (ExerciseAudio, IeltsAudio, SpeechClip))
        protected = protected or db.scalar(select(Exercise.id).where(
            (Exercise.audio_transcript.is_not(None)) | (Exercise.audio_url.is_not(None))).limit(1)) is not None
        protected = protected or db.scalar(select(LessonContent.id).where(
            (LessonContent.transcript.is_not(None)) | (LessonContent.media_url.is_not(None))).limit(1)) is not None
        protected = protected or db.scalar(select(IeltsTest.id).where(IeltsTest.skill == "listening").limit(1)) is not None
        if protected:
            log.warning("V5 audio lock: legacy reseeding skipped. Apply reviewed text-only changes with app.seed.v5_apply after staging verification.")
            if create_admin:
                ensure_admin(db)
                db.commit()
            return
        seed_plans_and_settings(db)
        stage("plans")
        seed_general(db)
        db.flush()
        stage("general courses")
        seed_levels(db)
        stage("levels")
        from app.seed.readings import sync_readings
        sync_readings(db)
        stage("readings")
        seed_ielts(db)
        apply_ielts_figures(db)
        stage("ielts")
        seed_placement(db)
        stage("placement")
        seed_vocab(db)
        db.flush()
        stage("vocabulary")
        seed_vocab_modules(db)
        stage("vocabulary modules")
        from app.seed.core_path import sync_core_path
        sync_core_path(db)
        seed_ielts_tests(db)
        from app.seed.listen_apply import add_listening_lessons
        add_listening_lessons(db)
        from app.seed.listen_apply import add_ielts_listening
        add_ielts_listening(db)
        from app.seed.listen_apply import add_speaking_lessons
        add_speaking_lessons(db)
        simplify_low_level_tfng(db)
        normalize_lesson_titles(db)
        prefix_practice_titles(db)
        apply_free_model(db)
        rename_names_in_database(db)
        from app.seed.grammar_patches import apply_grammar_patches
        apply_grammar_patches(db)
        from app.seed.v4_units import import_v4_units
        import_v4_units(db)
        apply_mongolian_review(db)
        apply_currency_fix(db)
        fix_question_order(db)
        from app.seed.enrich_units import enrich_units
        enrich_units(db)
        db.flush()
        from app.seed.v5_corrections import apply_corrections
        apply_corrections(db)
        db.flush()
        # Fresh installations should receive the reviewed V6 content as well.
        from app.seed.v6_quality import apply as apply_v6_quality
        apply_v6_quality(db, backup=False)
        if create_admin:
            ensure_admin(db)
        elif os.environ.get("ADMIN_EMAIL"):
            ensure_admin(db, strict=False)  # hosted deploys: create the admin from env when provided
        set_setting(db, "seed_hash", digest, description="Fingerprint of the content the seed last wrote")
        db.commit()
        stage("done")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--admin", action="store_true", help="create or promote the admin from ADMIN_EMAIL / ADMIN_PASSWORD")
    p.add_argument("--force", action="store_true", help="run the seed even if the content is unchanged")
    a = p.parse_args()
    run(a.admin, a.force)
