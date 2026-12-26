"""V6 content tests: no audio or production access."""
from types import SimpleNamespace
from app.seed.v6_quality import answer_matches, content, displayed_answer, reading_values, validate_data


def test_quality_data_has_48_unique_new_forms():
    stats = validate_data(content())
    assert stats["new_passages"] == 48
    assert stats["new_reading_questions"] == 240
    assert stats["unique_exam_passages"] == 70


def test_original_and_varied_keys():
    spec = content()["new_readings"]["b2"][0]["questions"][0]
    seen = set()
    for version in range(3, 11):
        val = reading_values(spec, "b2", version, 0)
        seen.add(val["correct_answer"]["key"])
        assert answer_matches(displayed_answer(SimpleNamespace(**val)), spec["answer"])
    assert seen == {"a", "b", "c"}


def test_pre_a1_guidance_is_shorter_with_bilingual_models():
    for s in content()["a0_writing"]:
        assert s["min_words"] < s["old_min"]
        assert s["prompt_mn"] and s["instructions_mn"]
        assert s["instructions"] != s["old_instructions"]


def test_all_high_levels_use_english_only_and_no_recordings():
    for level in ("b2", "c1", "c2"):
        assert all(q.get("mn") is None for form in content()["new_readings"][level] for q in form["questions"])
    assert all(s["lesson"] not in ("listen-it", "listening-practice", "listening") for s in content()["cards"])


def test_answer_guard_rejects_changed_keys_or_unreviewed_alternatives():
    assert answer_matches(["went"], ["went"])
    assert not answer_matches(["go"], ["went"])
    assert not answer_matches(["went", "go"], ["went"])
    assert not answer_matches("a bus", "a train")


def test_transactional_apply_replaces_only_reviewed_silent_exam(db):
    from app.models import Course, Module, Lesson, Exercise, Question
    from app.models.enums import CEFRLevel, Track, LessonType, Skill, ExerciseType, QuestionType
    from app.seed.v6_quality import apply
    reviewed = content()
    orig = reviewed["retained_readings"]["b2"][0]
    c = Course(slug="general-b2", title="B2", cefr_level=CEFRLevel.B2, track=Track.general_english)
    m = Module(slug="level-exam", title="Exam", course=c)
    l = Lesson(slug="level-exam", title="Exam", lesson_type=LessonType.revision, skill=Skill.grammar, module=m)
    def reading(form, transcript=None):
        ex = Exercise(lesson=l, title=orig["title"], passage=orig["passage"], variant=form,
                      skill=Skill.reading, exercise_type=ExerciseType.reading_comprehension, audio_transcript=transcript)
        for i, s in enumerate(orig["questions"]):
            ans = s["answer"]
            options = None if isinstance(ans, list) else [{"key":"a","text":ans},{"key":"b","text":"Unrelated"}]
            ex.questions.append(Question(order_index=i, question_type=QuestionType(s["type"]), prompt=s["prompt"],
                                         options=options, correct_answer={"accepted":ans} if isinstance(ans,list) else {"key":"a"}))
        return ex
    r3 = reading(3)
    protected = reading(5, "Do not change this recording script.")
    grammar_spec = next(s for s in reviewed["grammar"]["b2"] if s["prompt"] == "He ___ leave before the end, but he stayed.")
    g = Exercise(lesson=l, title="Grammar", variant=3, skill=Skill.grammar, exercise_type=ExerciseType.mixed_review)
    g.questions.append(Question(order_index=0, question_type=QuestionType.mcq, prompt=grammar_spec["prompt"],
                                options=[{"key":"a","text":"could have"},{"key":"b","text":"must have"},{"key":"c","text":"can have"}],
                                correct_answer={"key":"a"}))
    db.add(c)
    db.flush()
    ids = [q.id for q in r3.questions]
    counts, skipped = apply(db, backup=False)
    assert counts["new_reading_passages"] == 1
    assert counts["new_reading_questions"] == 5
    assert [q.id for q in r3.questions] == ids
    assert r3.passage == reviewed["new_readings"]["b2"][0]["passage"]
    assert protected.passage == orig["passage"]
    assert protected.audio_transcript == "Do not change this recording script."
    assert g.questions[0].prompt == grammar_spec["new_prompt"]
    assert g.questions[0].correct_answer == {"key":"a"}
    assert g.questions[0].explanation_en
    again, _ = apply(db, backup=False)
    assert not again.get("new_reading_passages") and not again.get("new_reading_questions")


def test_completed_review_is_a_snapshot_for_missed_non_listening_items():
    from app.models.enums import QuestionType
    from app.services.level_exam import completed_exam_review
    q = SimpleNamespace(id="q1", order_index=0, question_type=QuestionType.mcq, prompt="She ___ here.", 
                        correct_answer={"key":"a"}, options=[{"key":"a","text":"works"},{"key":"b","text":"work"}],
                        explanation_en="Use -s with she.", explanation_mn="She-тэй -s хэрэглэнэ.")
    ex = SimpleNamespace(order_index=0, skill="grammar", questions=[q])
    listening = SimpleNamespace(order_index=1, skill="listening", questions=[q])
    review = completed_exam_review([ex, listening], {"q1":SimpleNamespace(is_correct=False,response={"key":"b"})})
    assert len(review) == 1 and review[0]["given"] == "work" and review[0]["correct"] == "works"
    q.prompt = "New prompt"
    assert review[0]["prompt"] == "She ___ here."
    assert not completed_exam_review([ex], {"q1":SimpleNamespace(is_correct=True,response={"key":"a"})})
