"""Gives every original General English unit the same learning shape, using that unit's own content (nothing generic is pasted):

  Learning objectives   a tip block at the top of the first lesson (what the unit teaches, the rule headings, a typical mistake, where you use it)
  Warm-up               a task block under it (notice the unit's own example sentences, guess the rule, personalise one)
  Explanation, Examples, Guided practice (Practice lesson), Speaking or writing  -> already in the unit
  Independent practice  the unit check, now introduced as a no-notes check
  Review                'Find and fix' (graded error correction built from the unit's common mistakes) plus a short review note

Idempotent: a unit whose first lesson already starts with a 'Learning objectives' block is skipped. Units imported from V4 and the level-up exams are not touched."""
import json
import pathlib

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Course, Exercise, LessonContent, Module, Question
from app.models.enums import ContentBlockType as B, ExerciseType as E, LessonType as LT, QuestionType as Q, Skill as S
from app.services.levels import LEVEL_EXAM_SLUG

MARK = "Learning objectives"


def _v4_titles() -> set[str]:
    p = pathlib.Path(__file__).with_name("v4_units.json")
    return {u["title"] for units in json.loads(p.read_text(encoding="utf-8")).values() for u in units}


def _items(lesson, kind: B) -> list:
    for b in lesson.content_blocks:
        if b.block_type == kind and b.data:
            return b.data.get("items", [])
    return []


def _by_type(module: Module, *types: LT):
    return [l for l in module.lessons if l.lesson_type in types]


def _clean(s: str) -> str:
    return " ".join((s or "").split())


def _lead(block: LessonContent) -> str:
    return _clean(block.heading or "")


def _shift(lesson, n: int) -> None:
    for b in lesson.content_blocks:
        b.order_index += n


def _plan(module: Module):
    """Returns (objectives_en, objectives_mn, warmup_en, warmup_mn) built from the unit's own lessons, or None."""
    expl = (_by_type(module, LT.grammar_explanation) or [None])[0]
    vocab = (_by_type(module, LT.vocabulary) or [None])[0]
    reading = (_by_type(module, LT.reading) or [None])[0]
    skills = []
    for l in module.lessons:
        if l.lesson_type in (LT.writing, LT.speaking, LT.listening, LT.reading):
            skills.append(l.title)
    desc = _clean(module.description or "")
    desc_mn = _clean(module.description_mn or "")
    if expl is not None:
        rules = [_lead(b) for b in expl.content_blocks if b.block_type == B.rule and b.heading]
        rules = [r for r in rules if not r.lower().startswith("a quick way")][:3]
        ex = _items(expl, B.example)[:3]
        mistake = (_items(expl, B.common_mistake) or [None])[0]
        obj = [f"Goal: {desc or module.title}"]
        if rules:
            obj.append("Learn how it works: " + "; ".join(rules) + ".")
        if mistake:
            obj.append(f"Avoid a typical mistake: “{mistake['wrong']}” → “{mistake['right']}”")
        use = [t for t in skills if t.split(":")[0] in ("Writing", "Speaking", "Use it")][:2]
        if use:
            obj.append("Use it yourself in: " + "; ".join(use) + ".")
        obj_mn = []
        if module.title_mn:
            obj_mn.append(f"Энэ нэгжид: {module.title_mn}.")
        if desc_mn:
            obj_mn.append(desc_mn)
        if mistake and mistake.get("why_mn"):
            obj_mn.append(f"Түгээмэл алдаа: {mistake['wrong']} → {mistake['right']}. {mistake['why_mn']}")
        warm = ["Two minutes, before you read the explanation.", ""]
        if ex:
            warm.append("1. Read these sentences from the unit:")
            warm += [f"   • {x['en']}" for x in ex]
            warm.append("2. What do they have in common? Underline the words or endings you think carry the rule.")
        if rules:
            warm.append(f"3. Write one guess in your own words: “{rules[0]}”. Then read the explanation and check your guess.")
        else:
            warm.append("3. Write one guess about when we use this structure. Then read the explanation and check it.")
        warm.append("4. Change one of the sentences so that it is true for you.")
        warm_mn = ["Тайлбарыг уншихаасаа өмнө 2 минут: өгүүлбэрүүдийг уншаад ижил зүйлийг ол, дүрмийг өөрийнхөөрөө таамагла, дараа нь нэг өгүүлбэрийг өөртөө тохируулан өөрчил."]
        mn_ex = [x["mn"] for x in ex if x.get("mn")]
        if mn_ex:
            warm_mn.append("Орчуулга: " + " / ".join(mn_ex))
        return obj, obj_mn, warm, warm_mn
    if vocab is not None:
        words = []
        for b in vocab.content_blocks:
            if b.block_type == B.vocabulary_list and b.data:
                words = b.data.get("items", [])
        topic = module.title.replace("Vocabulary:", "").strip()
        obj = [f"Learn {len(words) or 'the'} key words for {topic.lower()}, with their meanings and examples."]
        if words:
            obj.append("Meet words such as: " + ", ".join(words[:6]) + ".")
        obj.append("Say each word aloud with its stress and match it with its meaning.")
        obj.append("Use at least three of the words in sentences about your own life.")
        obj_mn = [f"Энэ нэгжид: {module.title_mn}." if module.title_mn else "", desc_mn]
        warm = ["One minute, before you open the word list.", "",
                f"1. Write every English word you already know about “{topic.lower()}”. Stop after 60 seconds."]
        if words:
            warm.append("2. Now look at these words from the unit: " + ", ".join(words[:6]) + ". Mark each one ✓ (I know it) or ? (not sure).")
            warm.append("3. Choose the two words you most want to be able to use this week.")
        warm_mn = ["Үгсийн жагсаалтыг нээхээсээ өмнө 1 минут: сэдвээр мэдэх үгээ бич, дараа нь жагсаалтын үгсийг ✓ эсвэл ? гэж тэмдэглэ."]
        return obj, [x for x in obj_mn if x], warm, warm_mn
    if reading is not None:
        obj = [f"Goal: {desc or module.title}"]
        if skills:
            obj.append("Work through: " + "; ".join(skills[:4]) + ".")
        obj.append("Support every claim you make with something you read or heard.")
        warm = ["Two minutes, before you start.", "",
                f"1. The unit is about “{module.title}”. Write three ideas or words you expect to meet.",
                "2. Write one question you hope the texts will answer.",
                "3. After the last task, come back to this list and tick what you predicted."]
        return obj, [x for x in [f"Энэ нэгжид: {module.title_mn}." if module.title_mn else "", desc_mn] if x], warm, [
            "Эхлэхээсээ өмнө сэдвээр хүлээж буй санаа, үгээ бич; төгсөхдөө дахин шалга."]
    return None


def _review(module: Module):
    """Graded 'Find and fix' items from the unit's common mistakes."""
    expl = (_by_type(module, LT.grammar_explanation) or [None])[0]
    if expl is None:
        return []
    return _items(expl, B.common_mistake)


def enrich_units(db: Session) -> int:
    skip = _v4_titles()
    done = 0
    courses = db.scalars(select(Course).where(Course.slug.like("general-%"))).all()
    for course in courses:
        for module in sorted(course.modules, key=lambda m: m.order_index):
            lessons = sorted(module.lessons, key=lambda l: l.order_index)
            if not lessons or module.title in skip or any(l.slug == LEVEL_EXAM_SLUG for l in lessons):
                continue
            first = lessons[0]
            if any(b.heading == MARK for b in first.content_blocks):
                continue
            plan = _plan(module)
            if plan is None:
                continue
            obj, obj_mn, warm, warm_mn = plan
            _shift(first, 2)
            first.content_blocks.append(LessonContent(block_type=B.tip, order_index=0, heading=MARK, body_en="\n".join(f"• {o}" for o in obj),
                                                      body_mn="\n".join(obj_mn) or None))
            first.content_blocks.append(LessonContent(block_type=B.task_prompt, order_index=1, heading="Warm-up", body_en="\n".join(warm),
                                                      body_mn="\n".join(warm_mn) or None))
            rev = next((l for l in lessons if l.lesson_type == LT.revision), None)
            if rev is not None:
                _shift(rev, 1)
                rev.content_blocks.append(LessonContent(
                    block_type=B.tip, order_index=0, heading="Independent practice and review",
                    body_en="Do the check below without looking back at the explanation. Then read the feedback: for every wrong answer, say why it is wrong "
                            "and write the corrected sentence. Finish with “Find and fix” and one new sentence of your own.",
                    body_mn="Доорх шалгалтыг тайлбар харахгүйгээр хий. Буруу хариулт бүрийн шалтгааныг тайлбарлаж, зөв өгүүлбэрийг бич. Дараа нь «Find and fix» хэсгийг гүйцэтгэ."))
                items = _review(module)
                if not items:
                    tip = rev.content_blocks[-1]
                    tip.body_en = ("Do the check below without looking back at the word list. Then read the feedback: for every word you missed, "
                                   "say its meaning aloud and write one new sentence about your own life that uses it.")
                    tip.body_mn = ("Доорх шалгалтыг үгсийн жагсаалт харахгүйгээр хий. Андуурсан үг бүрийн утгыг дуу гарган хэл, "
                                   "тэр үгээр өөрийн амьдралын тухай нэг шинэ өгүүлбэр бич.")
                if items:
                    ex = Exercise(title="Find and fix", instructions_en="Each sentence has one mistake. Rewrite it correctly.",
                                  exercise_type=E.error_correction, skill=S.grammar, order_index=len(rev.exercises))
                    for i, it in enumerate(items[:4]):
                        ex.questions.append(Question(order_index=i, question_type=Q.error_correction, prompt=it["wrong"], points=1, difficulty=2,
                                                     correct_answer={"accepted": [it["right"]]}, explanation_en=it.get("why_en"),
                                                     explanation_mn=it.get("why_mn")))
                    rev.exercises.append(ex)
            done += 1
    db.commit()
    return done
