from app.seed.ielts_sets import TESTS


def test_speaking_sets_follow_the_real_interview_shape():
    sets = [t for t in TESTS if t["skill"] == "speaking" and "-part-" not in t["slug"]]
    assert len(sets) == 12
    for t in sets:
        if t["content"]["set"] > 10:  # the two full mocks (V4) use a shorter Part 1 and a cue card with four follow-ups
            p1, p23 = t["content"]["parts"]
            assert len(p1["prompts"]) >= 5 and p23["prompts"][0].startswith("Describe") and "You should say" in p23["prompts"][0]
            assert len(p23["prompts"]) >= 5 and t["minutes"] == 13
            continue
        p1, p23 = t["content"]["parts"]
        assert len(p1["prompts"]) == 12 and [x for x in p1["prompt_topics"] if x].__len__() == 3
        assert len(set(p1["prompts"])) == 12
        assert p23["prompts"][0].startswith("Describe") and "You should say" in p23["prompts"][0]
        assert len(p23["prompts"]) == 7 and len(p23["prompt_min_words"]) == 7 and p23["prompt_min_words"][0] == 150
        assert len(p1["prompt_min_words"]) == 12
        assert t["minutes"] == 13
