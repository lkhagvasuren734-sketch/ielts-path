from types import SimpleNamespace as NS

from app.services.answer_feedback import _completed, _comprehension_hint, _rank_practice

def test_multiple_underscore_gap():
    assert _completed(NS(prompt="Name: ______"), "Jo") == "Name: Jo"

def test_not_given_distinction():
    en, mn = _comprehension_hint("Not Given", "reading")
    assert "does not establish" in en and mn
    en, _ = _comprehension_hint("False", "reading")
    assert "contradicts" in en

def test_practice_prefers_related_item_from_another_exercise():
    q = NS(id="q", exercise_id="one", prompt="I ___ to work", question_type="gap_fill", grammar_tag="past")
    same = NS(id="a", exercise_id="one", prompt="I ___ at work", question_type="gap_fill", grammar_tag="past")
    unrelated = NS(id="b", exercise_id="two", prompt="Do you work?", question_type="mcq", grammar_tag="present")
    good = NS(id="c", exercise_id="three", prompt="She ___ to town", question_type="mcq", grammar_tag="past")
    assert _rank_practice([same,unrelated,good],q,{"work"}) is good
    assert _rank_practice([same,unrelated],q,{"work"}) is None
