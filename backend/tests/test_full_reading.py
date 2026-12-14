from app.seed.ielts_full_reading import FULL
from app.seed.ielts_sets import TESTS


def test_full_reading_structure():
    for t in FULL:
        parts = t["content"]["parts"]
        assert len(parts) == 3 and t["minutes"] == 60
        assert [len(p["passage"].split()) >= 700 for p in parts] == [True] * 3
        qs = [q for p in parts for q in p["questions"]]
        assert [q["n"] for q in qs] == list(range(1, 41))
        types = {q["type"] for q in qs}
        assert {"gap_fill", "tfng", "ynng", "mcq", "matching"} <= types
        for q in qs:
            if q["type"] in ("tfng", "ynng", "mcq", "matching"):
                assert q["answer"]["key"].lower() in {str(o["key"]).lower() for o in q["options"]}, q["n"]
        assert any(q["answer"].get("key") == "not given" for q in qs if q["type"] in ("tfng", "ynng"))


def test_full_reading_is_seeded_with_part_tests():
    slugs = {t["slug"] for t in TESTS}
    assert "full-reading-01" in slugs and "full-reading-01-part-3" in slugs
