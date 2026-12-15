from app.seed.ielts_writing_new import WRITING
from app.services.writing_benchmark import data_report, structure_report


def test_model_answers_meet_the_benchmark_and_report_the_figure_correctly():
    for n in range(1, 11):
        t1, t2 = WRITING[n]
        d = data_report(t1["model_answer"], t1)
        assert d["coverage"] >= 0.8 and not d["wrong_numbers"] and d["overview"], (n, d)
        for part, task in ((t1, 1), (t2, 2)):
            s = structure_report(part["model_answer"], task, part)
            assert s["ok"] == s["total"], (n, task, [c["key"] for c in s["checks"] if not c["ok"]])


def test_task1_checker_spots_missing_points_and_wrong_numbers():
    t1 = WRITING[1][0]
    d = data_report("The graph shows hours. TV rose to 77 hours in 2020. Sport was 7.", t1)
    assert d["coverage"] < 0.5 and "77" in d["wrong_numbers"] and not d["overview"]
    assert any(m["id"] == "tv" for m in d["missed"])
    assert data_report("anything", WRITING[1][1]) is None  # Task 2 has no figure


def test_structure_flags_a_weak_essay():
    s = structure_report("I like cars. They are fast. Cars are good.", 2)
    assert s["ok"] < s["total"] and {c["key"] for c in s["checks"] if not c["ok"]} >= {"length", "example", "conclusion"}


def test_writing_submission_returns_data_check_benchmark_and_model_answer(client, seeded):
    from tests.conftest import auth_headers
    from tests.test_ielts_tests import register
    h = auth_headers(register(client))
    pub = client.get("/api/v1/ielts-tests/set-01-writing", headers=h).json()
    blob = str(pub)
    assert "key_points" not in blob and "model_answer" not in blob and "figure_numbers" not in blob
    assert pub["parts"][0]["figure_svg"].startswith("<svg")
    good = {"0": WRITING[1][0]["model_answer"], "1": WRITING[1][1]["model_answer"]}
    weak = {"0": "The graph is about teenagers. TV went up to 77 hours. It is a graph " * 6, "1": "I like cars. " * 25}
    r_good = client.post("/api/v1/ielts-tests/set-01-writing/submit", headers=h, json={"answers": good}).json()
    r_weak = client.post("/api/v1/ielts-tests/set-01-writing/submit", headers=h, json={"answers": weak}).json()
    t_good, t_weak = r_good["result"]["tasks"][0], r_weak["result"]["tasks"][0]
    assert t_good["data"]["coverage"] >= 0.8 and not t_good["data"]["wrong_numbers"]
    assert t_weak["data"]["coverage"] < 0.4 and "77" in t_weak["data"]["wrong_numbers"]
    assert t_good["model_answer"] and t_good["structure"]["ok"] == t_good["structure"]["total"]
    assert r_good["band"] > r_weak["band"]


def test_key_points_accept_varied_learner_wording_and_reject_wrong_directions():
    from tests.writing_corpus import C
    total = hit = 0
    for n, items in C.items():
        for text, expect in items:
            got = set(data_report(text, WRITING[n][0])["covered"])
            assert got <= expect, (n, text[:50], got - expect)  # never credit a feature that was not described correctly
            total += len(expect)
            hit += len(expect & got)
    assert hit / total >= 0.95, (hit, total)
