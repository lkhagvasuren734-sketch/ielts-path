"""Build backend/app/seed/v4_mocks.json from the V4 IELTS mock markdown files and the listening-transcripts.json key file.

Usage: python3 build_v4_mocks.py <V4 package dir> <output.json>"""
import json
import re
import sys

pkg, out = sys.argv[1:3]
TR = {t["id"]: t["script"] for t in json.load(open(f"{pkg}/teacher-only/listening-transcripts.json", encoding="utf-8"))}
TFNG = [{"key": "true", "text": "True"}, {"key": "false", "text": "False"}, {"key": "not given", "text": "Not Given"}]
YNNG = [{"key": "yes", "text": "Yes"}, {"key": "no", "text": "No"}, {"key": "not given", "text": "Not Given"}]


def blank(s):
    return re.sub(r"_{2,}", "______", s)


def parse_questions(lines):
    qs, cur = [], None
    for l in lines:
        m = re.match(r"(\d+)\. (.*)$", l)
        if m:
            cur = {"num": int(m.group(1)), "prompt": m.group(2).strip(), "options": None, "answer": None, "why": ""}
            qs.append(cur)
        elif cur is not None and l.startswith("   - options: "):
            cur["options"] = [o.strip() for o in l[len("   - options: "):].split(";")]
        elif cur is not None and l.startswith("   - answer (teacher copy): "):
            cur["answer"] = json.loads(l[len("   - answer (teacher copy): "):])
        elif cur is not None and l.startswith("   - why: "):
            cur["why"] = l[len("   - why: "):].strip()
    return qs


def convert(ex_title, qs, headings):
    out = []
    t = ex_title.lower()
    for q in qs:
        ans = q["answer"]
        base = {"n": 0, "prompt": blank(q["prompt"]), "explanation": q["why"], "explanation_mn": ""}
        if q["options"]:
            key = ans["key"].upper()
            out.append({**base, "type": "mcq", "options": [{"key": "ABCDEFGH"[i], "text": x} for i, x in enumerate(q["options"])], "answer": {"key": key}})
        elif "true, false" in t:
            out.append({**base, "type": "tfng", "options": TFNG, "answer": {"key": ans["accepted"][0].lower()}})
        elif "yes, no" in t:
            out.append({**base, "type": "ynng", "options": YNNG, "answer": {"key": ans["accepted"][0].lower()}})
        elif t.startswith("match headings"):
            out.append({**base, "type": "matching", "options": [{"key": k, "text": x} for k, x in headings], "answer": {"key": ans["accepted"][0].lower()}})
        elif t.startswith("match each") or t.startswith("which paragraph"):
            out.append({**base, "type": "matching", "options": [{"key": k, "text": ""} for k in "ABCDEFG"], "answer": {"key": ans["accepted"][0].upper()}})
        else:
            out.append({**base, "type": "gap_fill", "answer": {"accepted": [a.lower() for a in ans["accepted"]]}})
    return out


def parse_mock(path, mock_id):
    L = open(path, encoding="utf-8").read().split("\n")
    sections = {}
    cur = None
    for i, l in enumerate(L):
        m = re.match(r"## IELTS Mock \d+ — (\w+)", l)
        if m:
            cur = m.group(1).lower()
            sections[cur] = []
        elif cur:
            sections[cur].append(l)
    res = {}
    for skill in ("reading", "listening"):
        parts, lines = [], sections[skill]
        idx = [i for i, l in enumerate(lines) if l.startswith("### ")]
        for a, b in zip(idx, idx[1:] + [len(lines)]):
            chunk = lines[a:b]
            title = chunk[0][4:].split("—", 1)[-1].strip()
            heading_list = []
            if skill == "reading":
                p0 = chunk.index("Passage:") if "Passage:" in chunk else None
                first_ex = next(i for i, l in enumerate(chunk) if l.startswith("#### Exercise"))
                body = [x for x in chunk[p0 + 1:first_ex] if x.strip()] if p0 is not None else []
                heading_list = [(m.group(1), m.group(2)) for x in body for m in [re.match(r"([ivx]+)\. (.*)$", x)] if m]
                passage = title + "\n\n" + "\n\n".join(x for x in body if not re.match(r"[ivx]+\. ", x))
                # the heading list sits between the passage and the exercises; drop its title line if present
                passage = re.sub(r"\n\nList of headings\n?", "\n\n", passage)
            else:
                am = re.search(r"\*\*Audio ID:\*\* (\S+)", "\n".join(chunk))
                passage = None
                if am:
                    transcript = TR[am.group(1)]
                else:
                    t0 = chunk.index("Audio transcript:")
                    t1 = next(i for i, l in enumerate(chunk) if l.startswith("#### Exercise"))
                    transcript = " ".join(x.strip() for x in chunk[t0 + 1:t1] if x.strip())
            ex_idx = [i for i, l in enumerate(chunk) if l.startswith("#### Exercise: ")]
            questions, instr = [], []
            for c, d in zip(ex_idx, ex_idx[1:] + [len(chunk)]):
                et = chunk[c][len("#### Exercise: "):].strip()
                qs = convert(et, parse_questions(chunk[c + 1:d]), heading_list)
                ins = [x for x in chunk[c + 1:d] if x.strip() and not re.match(r"(\d+\. |   - )", x)]
                if qs:
                    instr.append((qs, et))
                    questions += qs
            minutes = int(re.search(r"· (\d+) min", chunk[1]).group(1))
            part = {"title": title, "title_mn": title, "minutes": 20 if skill == "reading" else 8, "instructions": "", "questions": questions}
            if skill == "reading":
                part["passage"] = passage
            else:
                part["transcript"] = transcript
            parts.append((part, instr))
        res[skill] = parts
    # instructions per part: question ranges per exercise heading
    for skill in ("reading", "listening"):
        n = 0
        final = []
        for part, instr in res[skill]:
            texts = []
            for qs, et in instr:
                a, b = n + 1, n + len(qs)
                n = b
                texts.append(f"Questions {a}-{b}: {et}")
            part["instructions"] = part["instructions_mn"] = "  ".join(texts)
            final.append(part)
        res[skill] = final
    # writing
    wr = []
    w = sections["writing"]
    for tnum, (key) in enumerate(("Task 1", "Task 2"), 1):
        a = next(i for i, l in enumerate(w) if l.startswith(f"### {key}"))
        b = next((i for i, l in enumerate(w) if i > a and l.startswith("### ")), len(w))
        chunk = w[a:b]
        table = [l for l in chunk if l.startswith("|")]
        text = [l for l in chunk[2:] if l.strip() and not l.startswith("|") and not l.startswith("#### ") and not re.match(r"\d+\. |   - ", l)]
        if tnum == 2:
            prompt = next(re.match(r"1\. (.*)", l).group(1) for l in chunk if re.match(r"1\. ", l))
        else:
            prompt = " ".join(text)
            if not table:
                pass
        part = {"task": tnum, "prompt": prompt}
        if table:
            rows = [[c.strip() for c in r.strip("|").split("|")] for r in table if not re.match(r"\|[-:| ]+\|$", r)]
            part["table"] = rows
        wr.append(part)
    res["writing"] = wr
    # speaking
    sp = sections["speaking"]
    def grab(prefix):
        a = next(i for i, l in enumerate(sp) if l.startswith(prefix))
        b = next((i for i, l in enumerate(sp) if i > a and l.startswith("### ")), len(sp))
        return sp[a:b]
    p1 = [re.match(r"\d+\. (.*)", l).group(1) for l in grab("### Part 1") if re.match(r"\d+\. ", l)]
    p3 = [re.match(r"\d+\. (.*)", l).group(1) for l in grab("### Part 3") if re.match(r"\d+\. ", l)]
    p2c = grab("### Part 2")
    cue_lines = [l for l in p2c[2:] if l.strip() and not l.startswith("#### ") and not re.match(r"\d+\. |   - ", l) and not l.startswith("Prepare for")]
    res["speaking"] = {"part1": p1, "cue": " ".join(cue_lines), "part3": p3}
    return res


data = {"11": parse_mock(f"{pkg}/all-lessons-markdown/ielts-mock-01.md", 1), "12": parse_mock(f"{pkg}/all-lessons-markdown/ielts-mock-02.md", 2)}
for k, v in data.items():
    print(k, [len(p["questions"]) for p in v["reading"]], [len(p["questions"]) for p in v["listening"]], len(v["writing"]), len(v["speaking"]["part1"]), len(v["speaking"]["part3"]), v["speaking"]["cue"][:80])
json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
