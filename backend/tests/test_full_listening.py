from app.seed.ielts_sets import FULL_LISTENING, TESTS


def test_full_listening_matches_ielts_length_and_structure():
    assert FULL_LISTENING
    for n, parts in FULL_LISTENING.items():
        assert len(parts) == 4 and [p["minutes"] for p in parts] == [8, 8, 7, 7]
        words = [len(p["transcript"].split()) for p in parts]
        assert all(600 <= w <= 1100 for w in words), (n, words)
        assert 2700 <= sum(words) <= 4000, (n, sum(words))
        qs = [q for p in parts for q in p["questions"]]
        assert [len(p["questions"]) for p in parts] == [10, 10, 10, 10]
        assert {"gap_fill", "multi", "matching"} <= {q["type"] for q in qs}
        for q in qs:
            if q["type"] == "multi":
                assert len(q["answer"]["keys"]) == 2 and set(q["answer"]["keys"]) <= {o["key"] for o in q["options"]}
            if q["type"] == "matching":
                assert q["answer"]["key"] in {o["key"] for o in q["options"]}


def test_sets_use_the_full_listening():
    by = {t["slug"]: t for t in TESTS}
    for n in FULL_LISTENING:
        t = by[f"set-{n:02d}-listening"]
        assert t["minutes"] == 30 and f"set-{n:02d}-listening-part-4" in by
