"""The automatic writing rubric: off-topic answers, repetition and copying the task are scored down."""
from app.seed.exam_sections import B1, B2
from app.services.writing_rubric import score_writing
from tests.test_level_exam import ESSAY, OFF_TOPIC

B1_TASK, B2_TASK = B1["writing"][0], B2["writing"][0]


def test_on_topic_answer_keeps_its_score():
    r = score_writing(ESSAY, 120, prompt=B1_TASK)
    assert r["flags"] == [] and r["score"] >= 70 and r["criteria"]["relevance"] == 100


def test_off_topic_answer_is_capped():
    off = score_writing(OFF_TOPIC, 120, prompt=B1_TASK)
    on = score_writing(OFF_TOPIC, 120, prompt=B2_TASK)  # the same essay is on topic for the B2 task
    assert "off_topic" in off["flags"] and off["score"] <= 27
    assert on["flags"] == [] and on["score"] >= 70


def test_repeated_sentences_are_penalised():
    text = " ".join(["I like my city very much and I go to the park with my friends every weekend."] * 9)
    r = score_writing(text, 120, prompt=B1_TASK)
    assert "repetitive" in r["flags"] and r["score"] < 30 and r["effective_words"] < 30


def test_copying_the_task_does_not_count():
    r = score_writing(B1_TASK + " " + B1_TASK, 120, prompt=B1_TASK)
    assert "copied_prompt" in r["flags"] and r["effective_words"] == 0 and r["score"] < 30


def test_short_prompts_are_not_judged_for_topic():
    r = score_writing("I went to Khuvsgul lake with my family. We swam and rode horses. It was wonderful.", 20,
                      prompt="Write about your last holiday (60–80 words).")
    assert "relevance" not in r["criteria"] and "off_topic" not in r["flags"]
