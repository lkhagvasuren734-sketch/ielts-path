from app.seed.ielts_full_reading import READING
from app.seed.ielts_sets import TESTS


def test_full_reading_structure():
    assert READING
    for n, parts in READING.items():
        assert len(parts) == 3 and sum(p["minutes"] for p in parts) == 60
        assert all(len(p["passage"].split()) >= 700 for p in parts), n
        qs = [q for p in parts for q in p["questions"]]
        assert [q["n"] for q in qs] == list(range(1, 41))
        for q in qs:
            if q["type"] in ("tfng", "ynng", "mcq", "matching"):
                assert q["answer"]["key"].lower() in {str(o["key"]).lower() for o in q["options"]}, (n, q["n"])
        assert any(q["answer"].get("key") == "not given" for q in qs)
        assert {"gap_fill", "tfng", "ynng", "mcq", "matching"} <= {q["type"] for q in qs}


def test_sets_use_the_full_reading():
    by = {t["slug"]: t for t in TESTS}
    for n in READING:
        t = by[f"set-{n:02d}-reading"]
        assert t["minutes"] == 60 and t["content"]["parts"][0]["passage"] == READING[n][0]["passage"]
        assert f"set-{n:02d}-reading-part-3" in by
