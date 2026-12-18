"""Two original full-format IELTS Academic practice mocks (sets 11 and 12) from the V4 lesson package, built from v4_mocks.json
(see scripts/build_v4_mocks.py). Same structure as the other sets: Reading 3 passages / 40 questions, Listening 4 parts / 40 questions,
Writing Task 1 + 2, Speaking Parts 1-3. Not official or equated IELTS papers."""
import json
import pathlib
from html import escape

from app.seed.ielts_sets_lib import make_test, speaking_parts, writing_part

DATA = json.loads(pathlib.Path(__file__).with_name("v4_mocks.json").read_text(encoding="utf-8"))


def table_svg(rows: list[list[str]], title: str) -> str:
    """A plain SVG table for a Writing Task 1 prompt."""
    cols = len(rows[0])
    first_w, col_w, row_h = 220, 150, 38
    width, height = first_w + col_w * (cols - 1) + 40, row_h * len(rows) + 70
    out = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {width} {height}' width='{width}' height='{height}' font-family='Arial' font-size='15'>",
           f"<rect width='{width}' height='{height}' fill='#fff'/>",
           f"<text x='{width / 2}' y='28' text-anchor='middle' font-size='16' font-weight='bold'>{escape(title)}</text>"]
    for r, row in enumerate(rows):
        y = 50 + r * row_h
        if r == 0:
            out.append(f"<rect x='20' y='{y}' width='{width - 40}' height='{row_h}' fill='#e8eef7'/>")
        out.append(f"<line x1='20' y1='{y + row_h}' x2='{width - 20}' y2='{y + row_h}' stroke='#cbd5e1'/>")
        for c, cell in enumerate(row):
            x = 30 if c == 0 else first_w + 20 + (c - 1) * col_w + col_w / 2
            anchor = "start" if c == 0 else "middle"
            weight = "bold" if r == 0 else "normal"
            out.append(f"<text x='{x}' y='{y + 25}' text-anchor='{anchor}' font-weight='{weight}'>{escape(cell)}</text>")
    out.append("</svg>")
    return "".join(out)


def _cue(text: str) -> str:
    return text.replace(" You should say: - ", "\nYou should say:\n- ").replace(" - ", "\n- ") if "You should say: -" in text else text


def build_tests() -> list[dict]:
    tests = []
    for key, m in sorted(DATA.items(), key=lambda kv: int(kv[0])):
        n = int(key)
        writing = []
        for w in m["writing"]:
            part = writing_part(w["task"], w["prompt"])
            if w.get("table"):
                part["figure_svg"] = table_svg(w["table"], "Task 1 data table")
            writing.append(part)
        s = m["speaking"]
        sp = speaking_parts(s["part1"], _cue(s["cue"]), s["part3"])
        sp[0].update({"minutes": 5, "min_words": 30, "prompt_min_words": [30] * len(s["part1"])})
        sp[1].update({"minutes": 8, "min_words": 60, "prompt_min_words": [150] + [60] * len(s["part3"])})
        for part, minutes in zip(m["listening"], (8, 8, 7, 7)):  # 30 minutes in all, like the other sets
            part["minutes"] = minutes
        for skill, parts in (("listening", m["listening"]), ("reading", m["reading"]), ("writing", writing), ("speaking", sp)):
            tests.append(make_test(n, skill, parts))
    return tests
