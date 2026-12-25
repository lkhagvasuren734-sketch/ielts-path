"""Feedback on the student's own answer: the exact difference, the shared cause, notes on their own text and the unit behind repeated mistakes."""
import pytest
from sqlalchemy import select

from app.models import Answer, Course, Lesson, User
from app.models.enums import LessonType, Role
from app.services import answer_diagnosis as ad
from app.services.text_notes import notes
from tests.conftest import auth_headers, register


@pytest.mark.parametrize("given, accepted, prompt, kind", [
    ("go", ["goes"], "She ___ to work", "missing_s"),
    ("cats", ["cat"], "", "extra_s"),
    ("studys", ["studies"], "", "verb_form"),
    ("stop", ["stopped"], "", "needs_ed"),
    ("make", ["making"], "", "needs_ing"),
    ("breaked", ["broke"], "", "irregular"),
    ("broke", ["broken"], "", "verb_form"),
    ("stoped", ["stopped"], "", "spelling"),
    ("quick", ["quickly"], "", "adverb"),
    ("at", ["on"], "___ Monday", "preposition"),
    ("a umbrella", ["an umbrella"], "", "article"),
    ("dont know", ["don't know", "do not know"], "", "apostrophe"),
    ("recieve", ["receive"], "", "spelling"),
    ("13", ["30"], "", "number"),
    ("is from", ["is"], "She ___ from Mongolia.", "repeats_prompt"),
    ("She is from Mongolia", ["is"], "She ___ from Mongolia.", "whole_sentence"),
    ("Where he is going?", ["Where is he going?"], "", "word_order"),
    ("I student.", ["I am a student."], "", "missing_word"),
    ("She happy.", ["She is happy."], "", "missing_be"),
    ("We went home by a bus.", ["We went home by bus."], "", "extra_word"),
    ("Yes I am", ["Yes, I am."], "", "punctuation"),
    ("They was happy.", ["They were happy."], "They was happy.", "unchanged"),
    ("", ["was"], "", "blank"),
])
def test_names_the_exact_difference(given, accepted, prompt, kind):
    d = ad.diagnose(given, accepted, prompt)
    assert d and d["kind"] == kind and d["en"] and d["mn"]


def test_says_nothing_when_it_is_not_certain():
    for given, right in (("zzz", "was"), ("lost", "last"), ("sea", "see"), ("table", "honest"), ("15", "27")):
        assert ad.diagnose(given, [right]) is None
    assert ad.diagnose("recieve", ["receive"], typed=False) is None  # a chosen option is not a spelling mistake


def test_quotes_keep_the_students_capital_letters():
    assert "“Where is he going”" in ad.diagnose("Where he is going?", ["Where is he going?"])["en"]


def test_not_given_mix_ups():
    assert ad.diagnose_not_given("False", "Not Given")["kind"] == "not_given_missed"
    assert ad.diagnose_not_given("Not Given", "True")["kind"] == "not_given_over"
    assert ad.diagnose_not_given("Yes", "No")["kind"] == "opposite"
    assert ad.diagnose_not_given("a word", "True") is None


def test_shared_cause_needs_two_answers():
    f = ad.focus(["missing_s", None, "missing_s", "article"])
    assert f["kind"] == "missing_s" and f["en"].startswith("2 of your 4 mistakes")
    assert ad.focus(["missing_s", "article"]) is None and ad.focus([None, None]) is None and ad.focus([]) is None
    assert ad.improvement(3, 2)["en"] == "You missed 3 answers last time. 2 of them are right now, 1 to go."
    assert ad.improvement(3, 0) is None


def test_text_for_students_has_no_long_dashes():
    texts = [t for row in ad._FOCUS.values() for t in row]
    assert texts and not any("—" in t or "–" in t for t in texts)


def _kinds(text, **kw):
    return {n["kind"]: n for n in notes(text, **kw)}


def test_notes_quote_the_students_own_words():
    k = _kinds("My brother have a car and he don't let me drive it. Yesterday we didn't went to school.")
    assert k["he_verb"]["better"] == "he doesn't" and "he don't let me" in k["he_verb"]["quote"]
    assert k["after_did"]["better"] == "didn't go"
    k = _kinds("Although it was raining, but we went out. I am agree with my sister about this.")
    assert "although_but" in k and k["be_agree"]["better"] == "I agree"
    assert "linker" not in k  # a sentence with a mistake is not praised


@pytest.mark.parametrize("text", [
    "Does he have a car? I helped her and let it have some water.",
    "The doctor suggested that he have a rest. Attempts to repeat it have failed.",
    "She has a university degree, a European passport and a one-year visa.",
    "The number of people is growing. We didn't need a map and he didn't succeed.",
    "My brother and she have a shop. He is sure that you and she have met.",
    "Helping people is important. We need some more older players in the team.",
    "I woke up at 6 a.m. and made breakfast. Because of the rain, so many buses were late.",
    "I hope to see you soon. Please write back when you can.\nLove,\nDani",
])
def test_correct_sentences_are_left_alone(text):
    assert [n for n in notes(text) if n["tone"] == "fix"] == []


def test_a_mistake_that_comes_back_is_marked():
    first = notes("My sister is kind and she is tall. She have a dog.")
    second = notes("My friend lives in Erdenet now. He have a new job there.", earlier=first)
    assert next(n for n in second if n["kind"] == "he_verb")["again"] is True
    assert next(n for n in first if n["kind"] == "he_verb")["again"] is False


def test_a_transcript_gets_no_notes_on_capitals():
    k = _kinds("i live in darkhan with my family and i like it", speaking=True, min_words=40)
    assert "small_i" not in k and "capital" not in k and "full_stop" not in k and "length" in k


def test_a_short_lesson_prompt_never_makes_an_answer_off_topic():
    from app.services.practice import LESSON_TOPIC_WORDS
    from app.services.writing_rubric import score_writing
    prompt = "Write to your friend about your last holiday, or a day out. Where did you go? What did you like? What went wrong?"
    text = "Last summer we went to Khuvsgul with my family. The lake was cold but beautiful, and we swam every morning."
    assert "off_topic" not in score_writing(text, 20, prompt=prompt, min_topic_words=LESSON_TOPIC_WORDS)["flags"]
    assert "off_topic" in score_writing(text, 20, prompt=prompt)["flags"]  # the exam rule is unchanged


def _admin(client, db):
    h = auth_headers(register(client, email="admin@example.com", name="Admin"))
    db.scalar(select(User).where(User.email == "admin@example.com")).role = Role.admin
    db.commit()
    return h


def _submit(client, h, ex_id, answers):
    r = client.post(f"/api/v1/exercises/{ex_id}/submit", headers=h, json={"answers": answers})
    assert r.status_code == 200, r.text
    return r.json()


def test_lesson_answers_repeated_mistakes_and_written_notes(client, seeded, db):
    h = _admin(client, db)
    course = db.scalar(select(Course).where(Course.slug == "general-a2"))
    unit = next(m for m in course.modules if m.title == "Past Simple")
    lesson = next(l for l in unit.lessons if l.lesson_type == LessonType.grammar_exercises)
    gap = next(e for e in lesson.exercises if e.title == "Sentence completion")
    right = {str(q.id): q.correct_answer["accepted"][0] for q in gap.questions}
    ids = list(right)

    # An -s too many in two answers: each says so, and the exercise names the shared cause.
    bad = [{"question_id": i, "text": right[i] + ("s" if n < 2 else "")} for n, i in enumerate(ids)]
    first = _submit(client, h, gap.id, bad)
    assert [r["feedback"]["diagnosis"]["kind"] for r in first["results"] if not r["is_correct"]] == ["extra_s", "extra_s"]
    offered = [r["feedback"]["practice"]["question_id"] for r in first["results"] if r.get("feedback") and r["feedback"]["practice"]]
    assert len(offered) == len(set(offered))  # not the same practice question under every mistake
    assert "(" not in first["results"][0]["feedback"]["mistake_en"]
    assert first["focus"]["kind"] == "extra_s" and first["focus"]["count"] == 2 and first["improvement"] is None

    repeated = client.get("/api/v1/review/mistakes", headers=h).json()["repeated"]
    assert repeated[0]["title"] == "Past Simple" and repeated[0]["lesson_id"] in {str(l.id) for l in unit.lessons}
    assert "Past Simple: 2 wrong answers" in " ".join(a["en"] for a in client.get("/api/v1/reports/weekly", headers=h).json()["advice"])

    second = _submit(client, h, gap.id, [{"question_id": i, "text": right[i]} for i in ids])
    assert second["improvement"]["fixed"] == 2 and second["focus"] is None

    # Older than 30 days: no longer called a repeated mistake.
    from datetime import timedelta
    for a in db.scalars(select(Answer)):
        a.created_at -= timedelta(days=31)
    db.commit()
    assert client.get("/api/v1/review/mistakes", headers=h).json()["repeated"] == []

    writing = next(e for l in unit.lessons for e in l.exercises if any(q.question_type.value == "open_writing" for q in e.questions))
    qs = [{"question_id": str(q.id), "text": "Last summer we didn't went to the lake. She have a tent and we was happy."} for q in writing.questions]
    res = _submit(client, h, writing.id, qs)["results"][0]
    sub = client.get(f"/api/v1/writing/submissions/{res['submission_id']}", headers=h).json()
    assert {"after_did", "he_verb"} <= {n["kind"] for n in sub["feedback"]["rubric"]["notes"]}

    lesson = db.scalar(select(Lesson).where(Lesson.lesson_type == LessonType.speaking).limit(1))
    speak = next(e for e in lesson.exercises if any(q.question_type.value == "open_speaking" for q in e.questions))
    res = _submit(client, h, speak.id, [{"question_id": str(q.id), "transcript": "my sister is a doctor and she have two children"} for q in speak.questions])["results"][0]
    attempt = client.get(f"/api/v1/speaking/attempts/{res['submission_id']}", headers=h).json()
    assert "he_verb" in {n["kind"] for n in attempt["feedback"]["rubric"]["notes"]}


def test_ielts_result_explains_each_wrong_answer(client, seeded, db):
    h = _admin(client, db)
    from app.models import IeltsTest
    test = next(t for t in db.scalars(select(IeltsTest).where(IeltsTest.skill == "reading").order_by(IeltsTest.order_index))
                if {"tfng"} <= {q["type"] for p in t.content["parts"] for q in p["questions"]})
    qs = [q for p in test.content["parts"] for q in p["questions"]]
    ng = [q for q in qs if q["type"] == "tfng" and q["answer"]["key"].lower() == "not given"]
    r = client.post(f"/api/v1/ielts-tests/{test.slug}/submit", headers=h, json={"answers": {str(q["n"]): "false" for q in ng}, "seconds_used": 60})
    assert r.status_code in (200, 201), r.text
    out = r.json()["result"]
    wrong = {q["n"]: q for q in out["questions"]}
    assert all(wrong[q["n"]]["diagnosis"]["kind"] == "not_given_missed" for q in ng)
    assert out["focus"]["kind"] == "blank" and out["focus"]["mn"] is None  # IELTS is English only
    assert all(t["advice"] for t in out["types"])
