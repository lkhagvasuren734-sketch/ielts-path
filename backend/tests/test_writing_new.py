from app.seed.ielts_sets import TESTS
from app.seed.ielts_writing_new import WRITING


def test_all_ten_writing_sets_have_a_figure_for_task_1_and_an_essay_for_task_2():
    assert sorted(WRITING) == list(range(1, 11))
    for n, (t1, t2) in WRITING.items():
        assert t1["task"] == 1 and t1["figure_svg"].startswith("<svg") and "</svg>" in t1["figure_svg"] and t1["min_words"] == 150
        assert t2["task"] == 2 and t2["min_words"] == 250 and len(t2["prompt"]) > 60
    by = {t["slug"]: t for t in TESTS}
    assert by["set-04-writing"]["content"]["parts"][0]["figure_svg"] == WRITING[4][0]["figure_svg"]
    assert len({w[0]["figure_svg"] for w in WRITING.values()}) == 10  # ten different figures
