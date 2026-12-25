"""V5 narrowly scoped reading fixes. No seeding or audio generation.
Default: roll back after dry-run. Use --apply only after staging and source verification.
"""
import argparse
import copy
import json
from pathlib import Path

def records():
    return json.loads(Path(__file__).with_name("v5_reading_repairs.json").read_text(encoding="utf-8"))

def repair_exercise(ex, repair):
    """Preserve all IDs, answer keys, question types, points and exercise metadata."""
    if ex.skill != "reading" or ex.audio_transcript is not None or ex.audio_url is not None:
        raise ValueError("Refusing non-silent reading exercise")
    # "previous_…" is wording that an earlier V5 release may already have applied.
    if ex.passage not in (repair["original"], repair["passage"], *repair.get("previous_passages", [])):
        raise ValueError("Passage changed since audit: " + repair["unit"])
    by_order = {q.order_index: q for q in ex.questions}
    if len(by_order) != len(ex.questions):
        raise ValueError("Ambiguous question order: " + repair["unit"])
    changes = []
    for spec in repair["questions"]:
        q = by_order.get(spec["order"])
        if q is None or q.prompt not in (spec["old"], spec["new"], *spec.get("previous_prompts", [])) or (q.correct_answer or {}).get("key") != spec["key"]:
            raise ValueError("Question changed since audit: " + repair["unit"] + ":" + str(spec["order"]))
        if q.prompt_mn or q.explanation_mn:
            raise ValueError("A Mongolian translation now exists; review before replacing this question")
        options = copy.deepcopy(q.options)
        if "option_fix" in spec:
            fix = spec["option_fix"]
            matching = [o for o in options if o["key"] == spec["key"]]
            if len(matching) != 1 or matching[0]["text"] not in (fix["old"], fix["new"]):
                raise ValueError("Answer option changed since audit")
            matching[0]["text"] = fix["new"]
        if q.prompt != spec["new"] or q.explanation_en != spec["explanation"] or q.options != options:
            changes.append((q, spec, options))
    expected = {spec["order"]: spec["new"] for spec in repair["questions"]}
    new_prompts = [expected.get(q.order_index, q.prompt) for q in ex.questions]
    if len(set(new_prompts)) != len(new_prompts):
        raise ValueError("Duplicate prompts remain: " + repair["unit"])
    changed = ex.passage != repair["passage"]
    ex.passage = repair["passage"]
    for q, spec, options in changes:
        q.prompt = spec["new"]
        q.explanation_en = spec["explanation"]
        if q.options != options:
            q.options = options
    return int(changed), len(changes)

# Same protected scopes and hashing algorithm as scripts/v5_audio_guard.py.
AUDIO_SQL = r"""
WITH protected AS (
 SELECT 'exercise_audio' AS scope,id::text AS key,octet_length(data)::bigint AS bytes,encode(sha256(convert_to(jsonb_build_array(id,exercise_id,script_hash,voices,encode(sha256(data),'hex'))::text,'UTF8')),'hex') AS fingerprint FROM exercise_audio
 UNION ALL SELECT 'ielts_audio',id::text,octet_length(data)::bigint,encode(sha256(convert_to(jsonb_build_array(id,test_id,part_index,script_hash,voices,encode(sha256(data),'hex'))::text,'UTF8')),'hex') FROM ielts_audio
 UNION ALL SELECT 'speech_clips',id::text,octet_length(data)::bigint,encode(sha256(convert_to(jsonb_build_array(id,key,kind,encode(sha256(data),'hex'))::text,'UTF8')),'hex') FROM speech_clips
 UNION ALL SELECT 'exercise_transcripts',e.id::text,0::bigint,encode(sha256(convert_to(jsonb_build_array(e.id,e.lesson_id,e.assessment_id,e.audio_transcript,e.audio_url,e.data->'voices',c.cefr_level)::text,'UTF8')),'hex') FROM exercises e LEFT JOIN lessons l ON l.id=e.lesson_id LEFT JOIN modules m ON m.id=l.module_id LEFT JOIN courses c ON c.id=m.course_id WHERE e.audio_transcript IS NOT NULL OR e.audio_url IS NOT NULL
 UNION ALL SELECT 'ielts_listening_parts',t.id::text||':'||p.ordinality::text,0::bigint,encode(sha256(convert_to(jsonb_build_array(t.id,p.ordinality,p.part->'transcript',p.part->'voices')::text,'UTF8')),'hex') FROM ielts_tests t CROSS JOIN LATERAL jsonb_array_elements(t.content->'parts') WITH ORDINALITY AS p(part,ordinality) WHERE t.skill='listening'
 UNION ALL SELECT 'lesson_media',id::text,0::bigint,encode(sha256(convert_to(jsonb_build_array(id,lesson_id,transcript,media_url,data)::text,'UTF8')),'hex') FROM lesson_content WHERE transcript IS NOT NULL OR media_url IS NOT NULL
), summarized AS (SELECT scope,count(*)::bigint AS records,sum(bytes)::bigint AS bytes,encode(sha256(convert_to(string_agg(key||':'||fingerprint,',' ORDER BY key),'UTF8')),'hex') AS sha256 FROM protected GROUP BY scope)
SELECT scope,records,bytes,sha256 FROM summarized ORDER BY scope
"""

def fingerprints(db):
    from sqlalchemy import text
    rows = db.execute(text(AUDIO_SQL)).all()
    scopes = {r.scope for r in rows}
    required = {"exercise_audio", "exercise_transcripts", "ielts_audio", "ielts_listening_parts", "speech_clips"}
    if not required.issubset(scopes):
        raise RuntimeError("Cannot verify all protected audio scopes; refusing content update")
    return [tuple(r) for r in rows]

def apply_reading_repairs(db):
    from sqlalchemy import select
    from app.models import Course, Module, Lesson, Exercise, ExerciseAudio
    totals = [0, 0]
    for repair in records():
        ex = db.scalars(select(Exercise).join(Lesson).join(Module).join(Course).where(
            Course.slug == repair["course"], Module.slug == repair["unit"],
            Lesson.slug == "read-it", Exercise.skill == "reading"
        )).one()
        if db.scalar(select(ExerciseAudio.id).where(ExerciseAudio.exercise_id == ex.id).limit(1)) is not None:
            raise RuntimeError("Audio cache exists for " + repair["unit"])
        counts = repair_exercise(ex, repair)
        totals = [a+b for a,b in zip(totals, counts)]
    return totals

def repair_block(block, spec):
    if block.transcript is not None or block.media_url is not None:
        raise ValueError("Refusing a media or transcript block")
    old = (spec["old_en"], spec["old_mn"])
    new = (spec["en"], spec["mn"])
    current = (block.body_en, block.body_mn)
    if current not in (old, new, *((text, spec["mn"]) for text in spec.get("previous_en", []))):
        raise ValueError("Lesson text changed since audit: " + spec["unit"] + "/" + spec["heading"])
    changed = current != new
    if "note_en" in spec:
        original_data = block.data or {}
        data = copy.deepcopy(original_data)
        # Study notes appear inside the model-answer disclosure, not in the answer itself.
        for field, value in (("v5_review_en", spec["note_en"]), ("v5_review_mn", spec["note_mn"])):
            if field in data and data[field] != value:
                raise ValueError("Model answer review note has changed since audit")
            data[field] = value
        if data != original_data:
            block.data = data
            changed = True
    if current != new:
        block.body_en, block.body_mn = new
    return int(changed)

def apply_pilot_blocks(db):
    from sqlalchemy import select
    from app.models import Course, Module, Lesson, LessonContent
    specs = json.loads(Path(__file__).with_name("v5_pilot_blocks.json").read_text(encoding="utf-8"))
    changed = 0
    for spec in specs:
        if spec["lesson"] in ("listen-it", "listening") or spec["heading"].lower().startswith("listening"):
            raise ValueError("Listening lessons are locked")
        row = db.scalars(select(LessonContent).join(Lesson).join(Module).join(Course).where(
            Course.slug == spec["course"], Module.slug == spec["unit"],
            Lesson.slug == spec["lesson"], Lesson.skill != "listening",
            LessonContent.heading == spec["heading"]
        )).one()
        changed += repair_block(row, spec)
    return changed

def repair_ielts_question(content):
    # Do not replace entire IELTS tests or touch any transcript, voice or other part field.
    old = "Surname: Hargreaves — Name: Daniel ______"
    new = "Name: Daniel ______"
    result = copy.deepcopy(content)
    q = result["parts"][0]["questions"][0]
    if q.get("n") != 1 or q.get("answer", {}).get("accepted") != ["hargreaves"] or q.get("prompt") not in (old, new):
        raise ValueError("IELTS Set 1 question has changed; review before editing")
    q["prompt"] = new
    return result

def apply_ielts_question(db):
    from sqlalchemy import select
    from app.models import IeltsTest
    changed = 0
    for slug in ("set-01-listening", "set-01-listening-part-1"):
        test = db.scalars(select(IeltsTest).where(IeltsTest.slug == slug, IeltsTest.skill == "listening")).one()
        new = repair_ielts_question(test.content)
        if new != test.content:
            test.content = new
            changed += 1
    return changed

def run(apply=False):
    from sqlalchemy import text
    from app.db.session import SessionLocal
    from app.seed.v5_corrections import apply_corrections
    with SessionLocal() as db:
        # Stable protected snapshot for pre/post check. Never lock production until approved.
        db.execute(text("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ"))
        before = fingerprints(db)
        counts = apply_reading_repairs(db)
        blocks = apply_pilot_blocks(db)
        from app.seed.v5_names import align_names
        print(f"Names: {align_names(db)} texts given the reviewed names")
        db.flush()
        from app.seed.v5_pilot_lessons import apply_pilot_lessons
        lessons, not_found = apply_pilot_lessons(db)
        print(f"Pilot lessons: {lessons} texts rewritten, {len(not_found)} not found")
        for name in not_found:  # wording differs from the reviewed text, so nothing was written; review before release
            print("Pilot text not matched:", name)
        from app.seed.v5_ielts_lessons import apply_ielts_lessons
        ielts_texts, ielts_cards, not_found = apply_ielts_lessons(db)
        print(f"IELTS lessons: {ielts_texts} texts rewritten, {ielts_cards} study cards added, {len(not_found)} not found")
        for name in not_found:
            print("IELTS lesson text not matched:", name)
        ielts = apply_ielts_question(db)
        db.flush()
        fixed = apply_corrections(db)
        db.flush()
        from app.seed.v5_level_lessons import apply_level_lessons
        levels, levels_not_found = apply_level_lessons(db)  # after the corrections: reviewed against the corrected text
        db.flush()
        print(f"A0 to B2 lessons: {levels} texts rewritten, {len(levels_not_found)} not found")
        for name in levels_not_found:
            print("Lesson text not matched:", name)
        from app.seed.v5_option_order import mix_answer_order
        mixed, unreadable = mix_answer_order(db)  # after the wording, so every question has its final options
        db.flush()
        print(f"Answer order: {mixed} B1 and B2 questions mixed")
        for name in unreadable:
            print("Answer order not matched:", name)
        from app.seed.v5_advanced_lessons import apply_advanced_lessons
        advanced, challenges, advanced_not_found = apply_advanced_lessons(db)
        db.flush()
        print(f"C1 and C2 lessons: {advanced} texts rewritten, {challenges} challenge exercises added, {len(advanced_not_found)} not found")
        for name in advanced_not_found:
            print("C1/C2 text not matched:", name)
        if fingerprints(db) != before:
            raise RuntimeError("Protected audio fingerprint changed; rolling back")
        if apply:
            db.commit()
        else:
            db.rollback()
        print(f"{'Applied' if apply else 'Dry-run (rolled back)'}: {counts[0]} reading passages, {counts[1]} reading questions, {blocks} lesson blocks, {ielts} IELTS question copies, {fixed.changed} text corrections; audio fingerprints unchanged")
        # Not an error: this wording is simply not in the database, so nothing was changed for it. Review before release.
        for missing in fixed.unmatched:
            print("Correction not matched:", missing)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--apply", action="store_true", help="Commit only after staging verified and deployment approved")
    run(p.parse_args().apply)
