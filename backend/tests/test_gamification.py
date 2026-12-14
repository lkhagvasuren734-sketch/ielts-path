from app.services.gamification import BADGES, level_for_xp


def test_level_thresholds():
    assert level_for_xp(0)[0] == 1
    assert level_for_xp(99)[0] == 1
    assert level_for_xp(100)[0] == 2
    assert level_for_xp(399)[0] == 2
    assert level_for_xp(400)[0] == 3
    lvl, start, nxt = level_for_xp(150)
    assert (lvl, start, nxt) == (2, 100, 400)


def test_badge_keys_unique_and_metrics_known():
    keys = [b[0] for b in BADGES]
    assert len(keys) == len(set(keys))
    assert {b[1] for b in BADGES} <= {"lessons", "questions", "words", "longest_streak", "hours"}
