"""V6 reviewed, text-only curriculum upgrade. No external generator and no audio writes.

The read-only preflight and migration use the same exact old text/answer guards.
Question IDs and points stay unchanged. A changed or answered exam item is never
replaced. Completed learner answers can receive explanations without changing scores.
"""
from __future__ import annotations

import copy
import json
import re
import uuid
from collections import Counter
from pathlib import Path

LEVELS = ("a0", "a1", "a2", "b1", "b2", "c1", "c2")
BILINGUAL = {"a0", "a1", "a2", "b1"}


def content():
    return json.loads(Path(__file__).with_name("v6_quality.json").read_text(encoding="utf-8"))


def norm(value):
    return re.sub(r"\s+", " ", str(value or "").strip().casefold()).rstrip(".!?").strip()


def displayed_answer(question):
    answer = question.correct_answer or {}
    if "accepted" in answer:
        return answer["accepted"]
    return next((o.get("text") for o in (question.options or []) if o.get("key") == answer.get("key")), None)


def answer_matches(actual, reviewed):
    if isinstance(actual, list) and isinstance(reviewed, list):
        return {norm(v) for v in actual} == {norm(v) for v in reviewed}
    return isinstance(actual, str) and isinstance(reviewed, str) and norm(actual) == norm(reviewed)


def old_prompt_matches(actual, expected):
    # Exam builder only adds this exact prefix when a question occurs in a course.
    prefix = "According to the text, "
    return norm(actual) == norm(expected) or (
        actual.startswith(prefix) and norm(actual[len(prefix):]) == norm(expected)
    ) or (expected.startswith(prefix) and norm(expected[len(prefix):]) == norm(actual))


def reading_values(spec, level, variant, order):
    """Generate a fully keyed question while rotating MCQ answer positions."""
    kind = spec["type"]
    if kind == "gap_fill":
        options, answer = None, {"accepted": spec["answer"]}
    elif kind == "mcq":
        words = [spec["answer"], *spec["distractors"]]
        rotation = (variant + order + LEVELS.index(level)) % len(words)
        words = words[rotation:] + words[:rotation]
        options = [{"key": "abc"[i], "text": word} for i, word in enumerate(words)]
        answer = {"key": next(o["key"] for o in options if o["text"] == spec["answer"])}
    elif kind == "true_false_not_given":
        words = ["True", "False"] if level in {"a0", "a1", "a2"} else ["True", "False", "Not Given"]
        labels = {"True": "True (Үнэн)", "False": "False (Худал)", "Not Given": "Not Given (Мэдээлэлгүй)"}
        options = [{"key": "abc"[i], "text": labels[word] if level in {"a0", "a1"} else word}
                   for i, word in enumerate(words)]
        answer = {"key": "abc"[words.index(spec["answer"])]}
    else:
        raise ValueError(f"Unsupported reading item: {kind}")
    return {"question_type": kind, "prompt": spec["prompt"], "prompt_mn": None,
            "options": options, "correct_answer": answer, "explanation_en": spec["en"],
            "explanation_mn": spec.get("mn")}


def validate_data(data):
    """Offline structural checks plus exact passage support for new gap answers."""
    all_passages, all_titles = set(), set()
    assert set(data["grammar"]) == set(LEVELS)
    assert len(data["retained_readings"]["a0"]) == 10
    count = 0
    for level in LEVELS:
        specs = data["grammar"][level]
        assert len({s["prompt"] for s in specs}) == len(specs), level
        assert all(s["en"].strip() and (s.get("mn") if level in BILINGUAL else True) for s in specs)
        retained = data["retained_readings"][level]
        assert len(retained) == (10 if level == "a0" else 2)
        for r in retained:
            assert r["questions"] and all(q["en"] for q in r["questions"])
            p = norm(r.get("new_passage", r["passage"]))
            assert p not in all_passages
            all_passages.add(p)
        if level == "a0":
            continue
        new = data["new_readings"][level]
        assert [s["variant"] for s in new] == list(range(3, 11))
        true_values = set()
        for r in new:
            assert norm(r["passage"]) not in all_passages and r["title"] not in all_titles
            all_passages.add(norm(r["passage"]))
            all_titles.add(r["title"])
            assert len(r["questions"]) == 5
            assert Counter(q["type"] for q in r["questions"]) == {"mcq": 3, "gap_fill": 1, "true_false_not_given": 1}
            assert len({q["prompt"] for q in r["questions"]}) == 5
            for i, q in enumerate(r["questions"]):
                assert q["en"] and (q.get("mn") if level in BILINGUAL else True)
                v = reading_values(q, level, r["variant"], i)
                if v["options"]:
                    assert len({norm(o["text"]) for o in v["options"]}) == len(v["options"])
                    assert v["correct_answer"]["key"] in {o["key"] for o in v["options"]}
                if q["type"] == "gap_fill":
                    assert any(norm(a) in norm(r["passage"]) for a in q["answer"]), r["title"]
                if q["type"] == "true_false_not_given":
                    true_values.add(q["answer"])
                count += 1
        assert {"True", "False"} <= true_values
        if level in {"b2", "c1", "c2"}:
            assert "Not Given" in true_values
    assert count == 240 and len(all_passages) == 70
    assert len({(s["course"], s["unit"], s["lesson"], s["heading"]) for s in data["cards"]}) == len(data["cards"])
    assert all(s["en"].strip() and s["course"] for s in data["cards"])
    assert all(0 < s["min_words"] < s["old_min"] for s in data["a0_writing"])
    return {"new_passages": 48, "new_reading_questions": count, "unique_exam_passages": len(all_passages),
            "grammar_explanations": sum(len(v) for v in data["grammar"].values()), "lesson_cards": len(data["cards"])}


def apply(db, *, backup=True, strict=False):
    from sqlalchemy import select, text
    from app.models import Answer, Course, Exercise, ExerciseAudio, Lesson, LessonContent, Module, Question, WritingSubmission
    from app.models.enums import ContentBlockType, QuestionType
    from app.seed.v5_apply import AUDIO_SQL

    data = content()
    validate_data(data)
    count = Counter()
    skipped = []
    before = [tuple(r) for r in db.execute(text(AUDIO_SQL))]
    changes = []
    touched = set()

    def note(obj, **fields):
        old = {k: copy.deepcopy(getattr(obj, k)) for k, v in fields.items() if getattr(obj, k) != v}
        if not old:
            return False
        key = (obj.__tablename__, str(obj.id))
        if key in touched:
            # Preserve original values even if a row receives two independent improvements.
            row = next(r for r in changes if (r["table"], r["id"]) == key)
            for k, v in old.items():
                row["old"].setdefault(k, v)
        else:
            changes.append({"table": key[0], "id": key[1], "old": old})
            touched.add(key)
        for k, v in fields.items():
            setattr(obj, k, v)
        count[obj.__tablename__] += 1
        return True

    def find_lesson(course, unit, lesson):
        return db.scalar(select(Lesson).join(Module).join(Course).where(
            Course.slug == course, Module.slug == unit, Lesson.slug == lesson,
            Lesson.skill != "listening").with_for_update(of=Lesson))

    def safe(ex):
        return (ex.skill != "listening" and ex.audio_transcript is None and ex.audio_url is None
                and not db.scalar(select(ExerciseAudio.id).where(ExerciseAudio.exercise_id == ex.id).limit(1)))

    def lock_questions(ex):
        return list(db.scalars(select(Question).where(Question.exercise_id == ex.id)
                              .order_by(Question.order_index).with_for_update()))

    def has_answers(questions):
        return bool(questions and db.scalar(select(Answer.id).where(
            Answer.question_id.in_([q.id for q in questions])).limit(1)))

    def explain(q, spec):
        values = {}
        if not (q.explanation_en or "").strip():
            values["explanation_en"] = spec["en"]
        if spec.get("mn") and not (q.explanation_mn or "").strip():
            values["explanation_mn"] = spec["mn"]
        if values and note(q, **values):
            count["explanations_filled"] += 1

    exams = db.execute(select(Course.slug, Exercise).select_from(Exercise)
                       .join(Lesson, Exercise.lesson_id == Lesson.id)
                       .join(Module, Lesson.module_id == Module.id)
                       .join(Course, Module.course_id == Course.id).where(
        Course.slug.in_(["general-" + l for l in LEVELS]), Module.slug == "level-exam",
        Exercise.skill.in_(["grammar", "reading"])).with_for_update(of=Exercise)).all()

    if strict and exams:
        actual = Counter((course, str(ex.skill)) for course, ex in exams)
        expected = Counter({("general-" + level, skill): 10 for level in LEVELS for skill in ("grammar", "reading")})
        if actual != expected:
            raise RuntimeError(f"Exam structure changed since audit: {actual}")

    for course, ex in exams:
        level, variant = course.removeprefix("general-"), ex.variant or 1
        if not safe(ex):
            skipped.append(f"{course} exam {variant} {ex.skill}: media present")
            continue
        questions = lock_questions(ex)
        if ex.skill == "grammar":
            bank = {p: s for s in data["grammar"][level] for p in (s["prompt"], s.get("new_prompt", s["prompt"]))}
            for q in questions:
                spec = bank.get(q.prompt)
                if spec is None or not answer_matches(displayed_answer(q), spec["answer"]):
                    skipped.append(f"{course} exam {variant}: unmatched grammar {q.prompt[:70]}")
                    continue
                if spec.get("new_prompt") and q.prompt != spec["new_prompt"]:
                    if q.prompt_mn or has_answers([q]):
                        skipped.append(f"{course} exam {variant}: edited prompt has existing translation or answers")
                        continue
                    note(q, prompt=spec["new_prompt"])
                    count["exam_wording_fixes"] += 1
                explain(q, spec)
            continue
        retained = data["retained_readings"][level]
        original = retained[variant - 1] if level == "a0" else retained[(variant - 1) % 2]
        replacement = (data["new_readings"][level][variant - 3] if level != "a0" and 3 <= variant <= 10 else None)
        if replacement and ex.passage == replacement["passage"]:
            # Running twice does not overwrite any subsequent edits.
            continue
        old_passages = (original["passage"], original.get("new_passage", original["passage"]))
        matches = (ex.passage in old_passages and len(questions) == len(original["questions"])
                   and all((old_prompt_matches(q.prompt, s["prompt"]) or q.prompt == s.get("new_prompt"))
                           and answer_matches(displayed_answer(q), s["answer"])
                           for q, s in zip(questions, original["questions"])))
        if not matches:
            skipped.append(f"{course} exam {variant}: reading text or answer has changed")
            continue
        if replacement and not has_answers(questions) and not any(q.prompt_mn or q.explanation_mn for q in questions):
            note(ex, title=replacement["title"], passage=replacement["passage"])
            for i, (q, spec) in enumerate(zip(questions, replacement["questions"])):
                vals = reading_values(spec, level, variant, i)
                vals["question_type"] = QuestionType(vals["question_type"])
                if note(q, **vals):
                    count["new_reading_questions"] += 1
                    count["explanations_filled"] += 1
            count["new_reading_passages"] += 1
        else:
            if replacement:
                skipped.append(f"{course} exam {variant}: prior answers or translation; preserved old form")
            if original.get("new_passage") and ex.passage != original["new_passage"]:
                if has_answers(questions):
                    skipped.append(f"{course} exam {variant}: old currency item already answered")
                    continue
                note(ex, passage=original["new_passage"])
                count["currency_repairs"] += 1
            for q, s in zip(questions, original["questions"]):
                if s.get("new_prompt") and q.prompt != s["new_prompt"]:
                    if q.prompt_mn or has_answers([q]):
                        skipped.append(f"{course} exam {variant}: retained reading prompt historically answered")
                        continue
                    note(q, prompt=s["new_prompt"])
                    count["exam_wording_fixes"] += 1
                explain(q, s)

    # Beginner writing is guided by sentence frames rather than an inflated word target.
    for s in data["a0_writing"]:
        lesson = find_lesson("general-a0", s["unit"], s["lesson"])
        if lesson is None:
            skipped.append(f"A0 writing: {s['unit']} missing")
            continue
        for ex in lesson.exercises:
            if ex.skill != "writing" or not safe(ex):
                continue
            questions = lock_questions(ex)
            matches = [q for q in questions if q.prompt == s["old_prompt"] and q.min_words == s["old_min"]
                       and q.prompt_mn == s["old_prompt_mn"]]
            if not matches:
                continue
            q = matches[0]
            if len(matches) != 1 or has_answers([q]) or db.scalar(select(WritingSubmission.id).where(
                    WritingSubmission.question_id == q.id).limit(1)):
                skipped.append(f"A0 writing: {s['unit']} already answered or ambiguous")
                continue
            if (ex.instructions_en, ex.instructions_mn) != (s["old_instructions"], s["old_instructions_mn"]):
                skipped.append(f"A0 writing: {s['unit']} instructions changed")
                continue
            note(q, prompt=s["prompt"], prompt_mn=s["prompt_mn"], min_words=s["min_words"])
            note(ex, instructions_en=s["instructions"], instructions_mn=s["instructions_mn"])
            count["a0_scaffolds"] += 1

    # Reviewed non-listening corrections. Never replace a media-bearing content block.
    s = data["corrections"]["reported"]
    lesson = find_lesson(s["course"], s["unit"], s["lesson"])
    if lesson:
        for b in lesson.content_blocks:
            if (b.heading == s["heading"] and b.transcript is None and b.media_url is None
                    and (b.body_en, b.body_mn) == (s["old_en"], s["old_mn"])):
                note(b, body_en=s["new_en"], body_mn=s["new_mn"])
                count["ordinary_corrections"] += 1
    s = data["corrections"]["reading"]
    lesson = find_lesson(s["course"], s["unit"], s["lesson"])
    if lesson:
        for ex in lesson.exercises:
            if ex.skill == "reading" and safe(ex) and ex.title == s["title"] and ex.passage == s["old"]:
                note(ex, passage=s["new"])
                count["ordinary_corrections"] += 1

    for s in data["cards"]:
        lesson = find_lesson(s["course"], s["unit"], s["lesson"])
        if lesson is None:
            skipped.append(f"Study card missing lesson: {s['course']}/{s['unit']}/{s['lesson']}")
            continue
        if any(b.heading == s["heading"] for b in lesson.content_blocks):
            continue
        # The card is independent, without media references, and appended without changing IDs or existing order.
        block = LessonContent(id=uuid.uuid4(), block_type=ContentBlockType.tip,
                              order_index=max((b.order_index for b in lesson.content_blocks), default=-1) + 1,
                              heading=s["heading"], body_en=s["en"], body_mn=s.get("mn"))
        lesson.content_blocks.append(block)
        changes.append({"table": "lesson_content", "id": str(block.id), "inserted": True})
        count["study_cards"] += 1

    db.flush()
    after = [tuple(r) for r in db.execute(text(AUDIO_SQL))]
    if before != after:
        raise RuntimeError("V6 refused: audio or transcript fingerprint changed")
    if changes and backup:
        # A private DB-only snapshot of altered curriculum fields, not learner data, audio or credentials.
        db.execute(text("INSERT INTO v6_curriculum_backup (id, changes) VALUES (:id, CAST(:changes AS jsonb))"),
                   {"id": uuid.uuid4(), "changes": json.dumps(changes, ensure_ascii=False)})
    print("V6 quality:", dict(count), "protected audio unchanged;", len(skipped), "guarded skips")
    for name in skipped:
        print("V6 skipped:", name)
    return dict(count), skipped


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Commit reviewed text changes")
    parser.add_argument("--validate", action="store_true", help="Only validate the content offline")
    args = parser.parse_args()
    print(validate_data(content()))
    if not args.validate:
        from app.db.session import SessionLocal
        from sqlalchemy import text
        with SessionLocal() as session:
            session.execute(text("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ"))
            apply(session, strict=True)
            if args.apply:
                session.commit()
            else:
                session.rollback()
                print("V6 dry run: rolled back")
