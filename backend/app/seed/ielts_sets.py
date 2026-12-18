"""All IELTS practice sets: 10 sets x (Listening, Reading, Writing, Speaking) in the official full-test structure.

Listening: 4 sections x 10 questions (30 minutes). Reading: 3 passages (20 minutes each, 13-14 questions each, 40 in total).
Writing: Task 1 (20 minutes) and Task 2 (40 minutes). Speaking: Part 1 (about 5 minutes), Parts 2 and 3 (about 9 minutes)."""
from app.seed import ielts_ext_1, ielts_ext_2, ielts_sets_1_2, ielts_sets_3_4, ielts_sets_5_6, ielts_sets_7_8, ielts_sets_9_10
import importlib
import pkgutil
from pathlib import Path

from app.seed import ielts_full_reading
from app.seed.ielts_sets_lib import _q, make_test

SETS = {}
for m in (ielts_sets_1_2, ielts_sets_3_4, ielts_sets_5_6, ielts_sets_7_8, ielts_sets_9_10):
    SETS.update(m.SETS)
EXT = [ielts_ext_1, ielts_ext_2]
FULL_READING = dict(ielts_full_reading.READING)  # set number -> three full-length passages
for _info in pkgutil.iter_modules([str(Path(__file__).parent)]):
    if _info.name.startswith("ielts_full_reading_"):
        _m = importlib.import_module(f"app.seed.{_info.name}")
        FULL_READING[_m.N] = _m.TEST
from app.seed.ielts_speaking_new import build as build_speaking  # noqa: E402
from app.seed.ielts_writing_new import WRITING as NEW_WRITING  # noqa: E402
FULL_LISTENING = {}  # set number -> four full-length sections (about 3,000 words of script)
for _info in pkgutil.iter_modules([str(Path(__file__).parent)]):
    if _info.name.startswith("ielts_full_listening_"):
        _m = importlib.import_module(f"app.seed.{_info.name}")
        FULL_LISTENING[_m.N] = _m.PARTS


def _split(full):
    """One stand-alone test per part (e.g. Writing Part 1), graded on its own."""
    out = []
    for i, p in enumerate(full["content"]["parts"]):
        label = f"Part {i + 1}"
        out.append({**full, "slug": f"{full['slug']}-part-{i + 1}", "title": f"{full['title']} · {label}",
                    "title_mn": f"{full['title_mn']} · {label}", "minutes": p["minutes"],
                    "content": {"set": full["content"]["set"], "part_of": full["slug"], "parts": [p]}})
    return out


def _build():
    from app.seed.v4_mocks import build_tests  # sets 11 and 12: the two original full mocks
    tests = []
    for full in build_tests():
        tests.append(full)
        tests.extend(_split(full))
    for n in sorted(SETS):
        ext = next(m for m in EXT if n in m.L)
        s = SETS[n]
        if n in FULL_READING:
            s["reading"] = FULL_READING[n]  # full-length 700-900 word passages, 40 questions
        else:
            rd = s["reading"]
            for part_, items in zip(rd, ext.EXTRA[n]["reading"]):
                part_["questions"].extend(_q(*it) for it in items)
            rd.append(ext.R3[n])
        if n in FULL_LISTENING:
            s["listening"] = FULL_LISTENING[n]
        else:
            s["listening"].extend(ext.L[n])
        old = s["speaking"][1]["prompts"]
        s["speaking"] = build_speaking(n, old[0], old[1:4])  # real-test shape: 3 Part 1 topics, a cue card, 6 Part 3 questions
        if n in NEW_WRITING:
            s["writing"] = NEW_WRITING[n]  # Task 1 with a figure, Task 2 of a defined essay type
        for sk, parts in s.items():
            full = make_test(n, sk, parts)
            tests.append(full)
            tests.extend(_split(full))
    return tests


TESTS = _build()
