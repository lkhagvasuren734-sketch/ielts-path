"""Transactional regression with synthetic audio sentinels, never production data or provider APIs."""
import copy
import json
from pathlib import Path

from app.models import Course, Module, Lesson, LessonContent, Exercise, Question, IeltsTest, IeltsAudio, ExerciseAudio, SpeechClip
from app.models.enums import Track, CEFRLevel, Skill, LessonType, ContentBlockType, ExerciseType, QuestionType
from app.seed import v5_apply


def test_v5_content_upgrade_is_atomic_and_preserves_audio(db):
    courses, modules, lessons = {}, {}, {}
    exercises = {}
    blocks = []
    tests = []

    def get_lesson(course, unit, slug, skill, kind):
        if course not in courses:
            track = Track.ielts_academic if course == "ielts-academic" else Track.general_english
            level = CEFRLevel.B2 if track == Track.ielts_academic else CEFRLevel(course.split("-")[-1].upper())
            courses[course] = Course(slug=course, title=course, track=track, cefr_level=level)
            db.add(courses[course])
        if (course,unit) not in modules:
            modules[course,unit] = Module(slug=unit,title=unit,course=courses[course])
            db.add(modules[course,unit])
        if (course,unit,slug) not in lessons:
            lessons[course,unit,slug] = Lesson(slug=slug,title=slug,module=modules[course,unit],skill=skill,lesson_type=kind)
            db.add(lessons[course,unit,slug])
        return lessons[course,unit,slug]

    for r in v5_apply.records():
        lesson=get_lesson(r["course"],r["unit"],"read-it",Skill.reading,LessonType.reading)
        ex=Exercise(lesson=lesson,title=r["unit"],skill=Skill.reading,exercise_type=ExerciseType.reading_comprehension,passage=r["original"])
        db.add(ex)
        exercises[r["unit"]]=ex
        for q in r["questions"]:
            options=[{"key":q["key"],"text":q.get("option_fix",{}).get("old","answer")}]
            ex.questions.append(Question(order_index=q["order"],question_type=QuestionType.mcq,prompt=q["old"],
                correct_answer={"key":q["key"]},options=options))
    specs=json.loads(Path(v5_apply.__file__).with_name("v5_pilot_blocks.json").read_text(encoding="utf-8"))
    for s in specs:
        lesson=get_lesson(s["course"],s["unit"],s["lesson"],Skill.grammar,LessonType.grammar_explanation)
        block=LessonContent(lesson=lesson,heading=s["heading"],block_type=ContentBlockType.text,
            body_en=s["old_en"],body_mn=s["old_mn"],data={"collapsed":True} if "note_en" in s else None)
        db.add(block)
        blocks.append((block,s))
    protected=get_lesson("general-a0","fixture-audio","listen-it",Skill.listening,LessonType.listening)
    ex=Exercise(lesson=protected,title="Protected",skill=Skill.listening,exercise_type=ExerciseType.listening_comprehension,
        audio_transcript="Original protected words.",data={"voices":{"a":"original voice"}})
    db.add(ex)
    protected.content_blocks.append(LessonContent(block_type=ContentBlockType.audio,transcript="Original lesson media"))
    db.flush()
    db.add(ExerciseAudio(exercise_id=ex.id,script_hash="a"*64,data=b"test-sentinel-exercise",voices={"a":"original voice"}))
    db.add(SpeechClip(key="b"*64,kind="phrase",data=b"test-sentinel-speech"))
    for slug in ("set-01-listening","set-01-listening-part-1"):
        t=IeltsTest(slug=slug,title=slug,skill="listening",minutes=8,content={"parts":[{"transcript":"Original IELTS words.",
            "voices":{"a":"original IELTS voice"},"questions":[{"n":1,"prompt":"Surname: Hargreaves — Name: Daniel ______",
                "answer":{"accepted":["hargreaves"]}}]}]})
        db.add(t)
        db.flush()
        db.add(IeltsAudio(test_id=t.id,part_index=0,script_hash="c"*64,voices={"a":"original IELTS voice"},data=b"test-sentinel-ielts"))
        tests.append(t)
    db.commit()
    before=v5_apply.fingerprints(db)
    ids={k:{q.order_index:q.id for q in v.questions} for k,v in exercises.items()}
    keys={k:{q.id:copy.deepcopy(q.correct_answer) for q in v.questions} for k,v in exercises.items()}
    db.commit()

    v5_apply.run(apply=False)
    db.expire_all()
    assert all(b.body_en==s["old_en"] for b,s in blocks)
    assert v5_apply.fingerprints(db)==before
    db.commit()

    v5_apply.run(apply=True)
    db.expire_all()
    assert v5_apply.fingerprints(db)==before
    assert all(b.body_en==s["en"] for b,s in blocks)
    assert all(b.data["v5_review_en"]==s["note_en"] and b.data["collapsed"] for b,s in blocks if "note_en" in s)
    for k,v in exercises.items():
        assert {q.order_index:q.id for q in v.questions}==ids[k]
        assert {q.id:q.correct_answer for q in v.questions}==keys[k]
    assert all(t.content["parts"][0]["questions"][0]["prompt"]=="Name: Daniel ______" for t in tests)
    db.commit()
    v5_apply.run(apply=True)  # repeat must be a no-op
    db.expire_all()
    assert v5_apply.fingerprints(db)==before
