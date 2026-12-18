"""Reads the V4 markdown export and keeps, per General English unit, the learning goal and the focus rule (unit-specific text only;
the generic V4 warm-up and self-check lines are deliberately left out). Output: backend/app/seed/unit_goals.json"""
import json, re, sys, pathlib

src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
CYR = re.compile(r"[\u0400-\u04FF]")


def split_bi(text):
    text = text.strip()
    m = CYR.search(text)
    if not m:
        return text, ""
    if " / " in text and not CYR.search(text.split(" / ")[0]):
        a, b = text.split(" / ", 1)
        return a.strip(), b.strip()
    i = m.start()
    return text[:i].strip(), text[i:].strip()


result = {}
for p in sorted(src.glob("general-*.md")):
    slug = p.stem
    units = {}
    for u in p.read_text(encoding="utf-8").split("\n## ")[1:]:
        title = u.split("\n", 1)[0].strip()
        f = re.search(r"\*\*Focus rule / [^\n]*\*\*\n\n(.*?)\n\n", u, re.S)
        g = re.search(r"\*\*Learning goal / [^\n]*\*\*\n\n(.*?)\n\n", u, re.S)
        if not (f and g):
            continue
        fe, fm = split_bi(f.group(1))
        ge, gm = split_bi(g.group(1))
        units[title] = {"goal_en": ge, "goal_mn": gm, "focus_en": fe, "focus_mn": fm}
    result[slug] = units
out.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
print({k: len(v) for k, v in result.items()})
