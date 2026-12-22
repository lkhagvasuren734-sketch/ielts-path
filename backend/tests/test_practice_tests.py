"""The four full practice tests inside the IELTS Practice course."""
import re

from sqlalchemy import func, select

from app.models import Course, Lesson, Module, Question
from app.models.enums import CEFRLevel
from app.models.enums import QuestionType as Q
from app.seed.practice_tests import COUNT, build_lessons, renumber, seed_practice_tests
from app.seed.practice_writing_speaking import SPEAKING, WRITING
from app.services import tts
from tests.test_exam_versions import _student

PARTS = ["listening-section-1", "listening-section-2", "listening-section-3", "listening-section-4", "reading-passage-1", "reading-passage-2",
         "reading-passage-3", "writing-task-1", "writing-task-2", "part-1-interview", "part-2-cue-card", "part-3-discussion"]


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def _b2_student(client, db) -> dict:
    """The IELTS course opens once the B1 exam is passed."""
    h, user = _student(client, db)
    user.profile.current_level = CEFRLevel.B2
    db.commit()
    return h


def test_structure_and_keys():
    texts = set()
    for n in range(1, COUNT + 1):
        lessons = build_lessons(n)
        assert [x.slug for x in lessons] == PARTS
        listening, reading = lessons[:4], lessons[4:7]
        assert [len(x.exercises[0].questions) for x in listening] == [10] * 4
        assert [len(x.exercises[0].questions) for x in reading] == [13, 13, 14]
        for x in listening + reading:
            ex = x.exercises[0]
            source = ex.audio_transcript or ex.passage
            assert source not in texts
            texts.add(source)
            # the instruction ranges cover every question of the part exactly once, from 1
            ranges = [(int(a), int(b)) for a, b in re.findall(r"Questions (\d+)-(\d+):", ex.instructions_en)]
            assert [i for a, b in ranges for i in range(a, b + 1)] == list(range(1, len(ex.questions) + 1)), (n, x.slug)
            for q in ex.questions:
                assert q.explanation_en and q.prompt
                if q.question_type == Q.gap_fill:
                    assert "___" in q.prompt and q.correct_answer["accepted"]
                else:
                    assert q.correct_answer["key"] in {o["key"] for o in q.options}


def test_every_speaker_has_the_voice_chosen_for_it():
    for n in range(1, COUNT + 1):
        for x in build_lessons(n)[:4]:
            ex = x.exercises[0]
            assert {sp for sp, _ in tts.parse_script(ex.audio_transcript)} == set(ex.data["voices"]), (n, x.slug)


def test_writing_and_speaking_tasks():
    cues = set()
    for n in range(1, COUNT + 1):
        lessons = build_lessons(n)
        t1, t2 = lessons[7], lessons[8]
        assert t1.exercises[0].data["figure_svg"].startswith("<svg") and t1.exercises[0].questions[0].min_words == 150
        assert t2.exercises[0].questions[0].min_words == 250
        assert len(WRITING[n]["task1"]["model"].split()) >= 150 and len(WRITING[n]["task2"]["model"].split()) >= 250
        assert all(b.data["collapsed"] for x in lessons for b in x.content_blocks)
        assert [len(e.questions) for e in lessons[9].exercises] == [4, 4, 4]
        assert "You should say" in SPEAKING[n]["cue"] and len(lessons[11].exercises[0].questions) == 6
        cues.add(SPEAKING[n]["cue"])
    assert len(cues) == COUNT


def test_renumber():
    assert renumber("Questions 14-20: A.  Questions 21-23: B.", "14-20: А.  21-23: Б.") == ("Questions 1-7: A.  Questions 8-10: B.", "1-7: А.  8-10: Б.")


def test_seed_is_idempotent_and_follows_the_skill_modules(seeded, db):
    c = db.scalar(select(Course).where(Course.slug == "ielts-academic"))
    mods = sorted(c.modules, key=lambda m: m.order_index)
    assert [m.slug for m in mods][-COUNT:] == [f"practice-test-{n}" for n in range(1, COUNT + 1)]
    before = db.scalar(select(func.count(Question.id)))
    assert seed_practice_tests(db, c) == 0
    assert db.scalar(select(func.count(Question.id))) == before


def test_student_can_open_any_part_and_the_key_scores_full_marks(client, seeded, db):
    h = _b2_student(client, db)
    lessons = db.scalars(select(Lesson).join(Module).where(Module.slug == "practice-test-1").order_by(Lesson.order_index)).all()
    tree = client.get("/api/v1/courses/ielts-academic", headers=h).json()
    module = next(m for m in tree["modules"] if m["slug"] == "practice-test-1")
    assert len(module["lessons"]) == 12
    for x in lessons[:7][::-1]:  # last part first: no part waits for another
        r = client.get(f"/api/v1/lessons/{x.id}", headers=h)
        assert r.status_code == 200, r.text
        ex = x.exercises[0]
        answers = [{"question_id": str(q.id), **({"key": q.correct_answer["key"]} if "key" in q.correct_answer else {"text": q.correct_answer["accepted"][0]})}
                   for q in ex.questions]
        r = client.post(f"/api/v1/exercises/{ex.id}/submit", headers=h, json={"answers": answers, "time_spent_seconds": 60})
        assert r.status_code == 200, r.text
        assert float(r.json()["score"]) == 100, (x.slug, [i for i in r.json()["results"] if not i["is_correct"]])


def test_paragraph_letters_are_shown_as_the_answer(client, seeded, db):
    h = _b2_student(client, db)
    q = next(q for n in range(1, COUNT + 1) for x in db.scalars(select(Lesson).join(Module).where(Module.slug == f"practice-test-{n}", Lesson.slug == "reading-passage-2"))
             for q in x.exercises[0].questions if q.question_type == Q.matching and all(o["text"] == o["key"] for o in q.options))
    wrong = next(o["key"] for o in q.options if o["key"] != q.correct_answer["key"])
    answers = [{"question_id": str(o.id), **({"key": wrong} if o.id == q.id else {"key": o.options[0]["key"]} if o.options else {"text": "x"})}
               for o in q.exercise.questions]
    r = client.post(f"/api/v1/exercises/{q.exercise_id}/submit", headers=h, json={"answers": answers, "time_spent_seconds": 60})
    assert r.status_code == 200, r.text
    item = next(i for i in r.json()["results"] if i["question_id"] == str(q.id))
    assert item["correct_answer"] == q.correct_answer["key"] and item["your_answer"] == wrong
