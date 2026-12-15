from types import SimpleNamespace

from app.seed.ielts_tests_data import multi
from app.services.ielts_tests import _grade_objective


def _test(qs):
    return SimpleNamespace(content={"parts": [{"title": "Section", "questions": qs}]})


def test_choose_two_scores_each_correct_letter_once():
    qs = multi(1, "g1", "Which TWO things are mentioned?", [("A", "a"), ("B", "b"), ("C", "c"), ("D", "d"), ("E", "e")], "BD")
    full = _grade_objective(_test(qs), {"1": "B", "2": "D"})
    assert (full["raw"], full["total"]) == (2, 2)
    swapped = _grade_objective(_test(qs), {"1": "D", "2": "B"})
    assert swapped["raw"] == 2                      # order does not matter
    one_wrong = _grade_objective(_test(qs), {"1": "B", "2": "A"})
    assert one_wrong["raw"] == 1
    repeated = _grade_objective(_test(qs), {"1": "B", "2": "B"})
    assert repeated["raw"] == 1                     # the same letter twice earns one mark only
    assert _grade_objective(_test(qs), {})["raw"] == 0
