"""Build backend/app/seed/v4_units.json from the V4 lesson export (markdown): only the units the site does not have yet.

Usage: python3 build_v4_units.py <V4 all-lessons-markdown dir> <old export dir> <output.json>
(old export = the markdown export of the current site content, used to find which units are new)."""
import glob
import json
import os
import re
import sys

src, old, out = sys.argv[1:4]
CEFR = {"general-a0": "general-a0", "general-a1": "general-a1", "general-a2": "general-a2", "general-b1": "general-b1",
        "general-b2": "general-b2", "general-c1": "general-c1", "general-c2": "general-c2"}


def headings(path):
    return [l[3:].strip() for l in open(path, encoding="utf-8") if l.startswith("## ")]


def parse_questions(lines):
    qs, cur = [], None
    for l in lines:
        m = re.match(r"(\d+)\. (.*)$", l)
        if m:
            cur = {"prompt": m.group(2).strip(), "options": None, "answer": None, "why": ""}
            qs.append(cur)
        elif cur is not None and l.startswith("   - options: "):
            cur["options"] = [o.strip() for o in l[len("   - options: "):].split(";")]
        elif cur is not None and l.startswith("   - answer (teacher copy): "):
            cur["answer"] = json.loads(l[len("   - answer (teacher copy): "):])
        elif cur is not None and l.startswith("   - why: "):
            cur["why"] = l[len("   - why: "):].strip()
        elif cur is not None and l.strip() and not l.startswith("   -"):
            cur["prompt"] += " " + l.strip()
    return qs


def parse_lesson(title, chunk):
    meta = re.match(r"\*(\w+) · (\d+) min · (FREE|members)\*(?: · (.*))?", chunk[0])
    ltype, minutes, access, mn = meta.group(1), int(meta.group(2)), meta.group(3), (meta.group(4) or "").strip()
    lesson = {"title": title, "title_mn": mn or None, "type": ltype, "minutes": minutes, "premium": access != "FREE", "blocks": [], "exercises": []}
    i = 1
    cur_ex, mode, buf = None, "blocks", []

    def flush_block(head, body, mn_body):
        text = "\n".join(body).strip()
        if head or text:
            lesson["blocks"].append({"heading": head, "en": text, "mn": mn_body})

    head, body, mnb = None, [], None
    exlines = []
    while i < len(chunk):
        l = chunk[i]
        if l.startswith("#### Exercise: "):
            flush_block(head, body, mnb); head, body, mnb = None, [], None
            cur_ex = {"title": l[len("#### Exercise: "):].strip(), "instructions": [], "passage": None, "transcript": None, "lines": []}
            lesson["exercises"].append(cur_ex)
            mode = "ex_instr"
        elif cur_ex is not None and mode.startswith("ex"):
            if re.match(r"\*\*(.+)\*\*$", l.strip()) and not re.match(r"\d+\. ", l):
                mode = "blocks"; cur_ex = None
                head, body, mnb = re.match(r"\*\*(.+)\*\*$", l.strip()).group(1), [], None
            elif l.strip() == "Passage:":
                mode = "ex_passage"; cur_ex["passage"] = []
            elif l.strip() == "Audio transcript:":
                mode = "ex_transcript"; cur_ex["transcript"] = []
            elif re.match(r"\d+\. ", l):
                mode = "ex_q"; cur_ex["lines"].append(l)
            elif mode == "ex_instr":
                cur_ex["instructions"].append(l)
            elif mode == "ex_passage":
                cur_ex["passage"].append(l)
            elif mode == "ex_transcript":
                cur_ex["transcript"].append(l)
            else:
                cur_ex["lines"].append(l)
        else:
            m = re.match(r"\*\*(.+)\*\*$", l.strip())
            if m:
                flush_block(head, body, mnb); head, body, mnb = m.group(1), [], None
            elif l.startswith("> MN: "):
                mnb = l[6:].strip()
            else:
                body.append(l)
        i += 1
    flush_block(head, body, mnb)
    for ex in lesson["exercises"]:
        ex["instructions"] = " ".join(x.strip() for x in ex["instructions"] if x.strip())
        ex["passage"] = "\n".join(ex["passage"]).strip() if ex["passage"] else None
        ex["transcript"] = "\n".join(ex["transcript"]).strip() if ex["transcript"] else None
        ex["questions"] = parse_questions(ex.pop("lines"))
    return lesson


result = {}
for path in sorted(glob.glob(os.path.join(src, "general-*.md"))):
    name = os.path.basename(path)[:-3]
    have = set(headings(os.path.join(old, name + ".md")))
    lines = open(path, encoding="utf-8").read().split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith("## ")]
    mods = []
    for a, b in zip(idx, idx[1:] + [len(lines)]):
        title = lines[a][3:].strip()
        if title in have:
            continue
        chunk = lines[a + 1:b]
        # header: Mongolian/subtitle line, then the description, up to the first lesson
        j = next(k for k, l in enumerate(chunk) if l.startswith("### "))
        head = [x.strip() for x in chunk[:j] if x.strip()]
        sub, desc = (head + ["", ""])[:2]
        lessons = []
        lidx = [k for k, l in enumerate(chunk) if l.startswith("### ")]
        for c, d in zip(lidx, lidx[1:] + [len(chunk)]):
            lessons.append(parse_lesson(chunk[c][4:].strip(), chunk[c + 1:d]))
        mods.append({"title": title, "subtitle": sub, "description": desc, "after_exam": title.startswith("Independent transfer check"), "lessons": lessons})
    if mods:
        result[name] = mods
json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print({k: [m["title"] for m in v] for k, v in result.items()})
print(sum(len(m["lessons"]) for v in result.values() for m in v), "lessons")
