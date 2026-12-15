"""Builders for the IELTS practice sets (10 sets x 4 skills, two timed parts per skill).

Format and timing follow the official IELTS Academic test: Listening about 7.5 minutes of work per 10 questions,
Reading 20 minutes per passage, Writing 20 + 40 minutes, Speaking Part 1 about 5 minutes and Part 2 + 3 about 9 minutes.
All texts and questions are original; they are written to follow the same question types as the official papers."""
from app.seed.ielts_tests_data import TFNG, YNNG, abc, gap, mcq, short, tfng, ynng  # noqa: F401  (re-exported)

RULE = {
    "gap_fill": ("Complete the {what}. Write {limit} for each answer.", "{what_mn} бөглөнө үү. Хариулт бүрт {limit_mn} бичнэ."),
    "short": ("Answer the questions. Write {limit} for each answer.", "Асуултад хариулна уу. Хариулт бүрт {limit_mn} бичнэ."),
    "mcq": ("Choose the correct letter, A, B or C.", "Зөв үсгийг (A, B эсвэл C) сонгоно уу."),
    "multi": ("Choose TWO letters, A-E.", "Хоёр үсгийг (A-E) сонгоно уу."),
    "matching": ("Match each item with the correct letter.", "Зүйл бүрийг зөв үсэгтэй тааруулна уу."),
    "tfng": ("Do the statements agree with the information in the passage? Choose TRUE, FALSE or NOT GIVEN.",
             "Өгүүлбэрүүд эхийн мэдээлэлтэй тохирч байна уу? TRUE, FALSE эсвэл NOT GIVEN сонгоно уу."),
    "ynng": ("Do the statements agree with the views of the writer? Choose YES, NO or NOT GIVEN.",
             "Өгүүлбэрүүд зохиогчийн үзэлтэй тохирч байна уу? YES, NO эсвэл NOT GIVEN сонгоно уу."),
}
LIMITS = {"one": ("ONE WORD ONLY", "НЭГ ҮГ ЛЭЭ"), "two": ("NO MORE THAN TWO WORDS", "ХОЁРООС ИЛҮҮГҮЙ ҮГ"),
          "twonum": ("NO MORE THAN TWO WORDS AND/OR A NUMBER", "ХОЁРООС ИЛҮҮГҮЙ ҮГ ба/эсвэл ТОО")}
WHAT = {"notes": ("notes", "Тэмдэглэлийг"), "sentences": ("sentences", "Өгүүлбэрүүдийг"), "form": ("form", "Маягтыг"), "table": ("table", "Хүснэгтийг")}


def _q(code, prompt, *rest):
    if code == "g":
        return gap(0, prompt, rest[0], rest[1] if len(rest) > 1 else "")
    if code == "s":
        return short(0, prompt, rest[0], rest[1] if len(rest) > 1 else "")
    if code == "m":
        opts, key = rest[0], rest[1]
        return mcq(0, prompt, abc(*opts), key, rest[2] if len(rest) > 2 else "")
    if code == "t":
        return tfng(0, prompt, rest[0], rest[1] if len(rest) > 1 else "")
    if code == "y":
        return ynng(0, prompt, rest[0], rest[1] if len(rest) > 1 else "")
    raise ValueError(code)


def part(title, title_mn, items, *, script=None, passage=None, limit="twonum", what="notes", minutes=8):
    """items: ('g', prompt, accepted, why) | ('m', prompt, [a, b, c], key, why) | ('t'|'y', prompt, key, why) | ('s', ...)"""
    p = {"title": title, "title_mn": title_mn, "minutes": minutes, "questions": [_q(*it) for it in items], "_limit": limit, "_what": what}
    if script:
        p["transcript"] = script
    if passage:
        p["passage"] = passage
    return p


def finish(parts):
    """Number the questions across the parts and write the instructions for each group of the same question type."""
    n = 0
    for p in parts:
        if "questions" not in p:
            continue
        groups, last = [], None
        for q in p["questions"]:
            n += 1
            q["n"] = n
            if last == q["type"]:
                groups[-1][2] = n
            else:
                groups.append([q["type"], n, n])
                last = q["type"]
        if p.get("instructions"):
            p.pop("_limit", None), p.pop("_what", None)
            continue
        lim, wh = LIMITS[p.pop("_limit", "twonum")], WHAT[p.pop("_what", "notes")]
        en, mn = [], []
        for typ, a, b in groups:
            e, m = RULE["gap_fill" if typ == "gap_fill" else typ]
            kw = dict(what=wh[0], what_mn=wh[1], limit=lim[0], limit_mn=lim[1])
            rng = f"Questions {a}-{b}" if a != b else f"Question {a}"
            en.append(f"{rng}: {e.format(**kw)}")
            mn.append(f"{a}-{b}: {m.format(**kw)}" if a != b else f"{a}: {m.format(**kw)}")
        p["instructions"], p["instructions_mn"] = "  ".join(en), "  ".join(mn)
    return parts


def writing_part(task, prompt, data=None, min_words=None):
    t1 = task == 1
    return {"title": f"Task {task}", "task": task, "min_words": min_words or (150 if t1 else 250), "minutes": 20 if t1 else 40, "prompt": prompt,
            **({"data": data} if data else {}),
            "hint": ("You should spend about 20 minutes on this task. Write at least 150 words." if t1 else "You should spend about 40 minutes on this task. Write at least 250 words."),
            "hint_mn": ("Энэ даалгаварт 20 минут зарцуул. Дор хаяж 150 үг бич." if t1 else "Энэ даалгаварт 40 минут зарцуул. Дор хаяж 250 үг бич.")}


def speaking_parts(p1, cue, p3):
    return [
        {"title": "Part 1: Interview", "title_mn": "1-р хэсэг: Ярилцлага", "part": 1, "minutes": 5, "min_words": 30, "prompts": p1,
         "hint": "The examiner asks about familiar topics. Answer each question in 2-4 sentences (about 20-30 seconds).",
         "hint_mn": "Шалгагч танил сэдвээр асууна. Асуулт бүрт 2-4 өгүүлбэрээр (20-30 секунд) хариул."},
        {"title": "Part 2 and 3: Long turn and discussion", "title_mn": "2, 3-р хэсэг: Урт хариулт ба хэлэлцүүлэг", "part": 2, "minutes": 9, "min_words": 80,
         "prompts": [cue] + p3,
         "hint": "Part 2: take one minute to make notes, then speak for one to two minutes. Part 3: answer the discussion questions in more depth (4-6 sentences).",
         "hint_mn": "2-р хэсэг: 1 минут тэмдэглэл хийгээд 1-2 минут ярь. 3-р хэсэг: хэлэлцүүлгийн асуултад илүү дэлгэрэнгүй (4-6 өгүүлбэр) хариул."},
    ]


SKILL_TITLE = {"listening": ("Listening", "Сонсох"), "reading": ("IELTS Reading", "IELTS унших"), "writing": ("IELTS Writing", "IELTS бичих"), "speaking": ("Speaking", "Ярих")}
DESC = {
    "listening": ("Four timed sections, 40 questions: form and note completion, multiple choice, discussion and lecture.", "Хугацаатай 4 хэсэг, 40 асуулт: маягт ба тэмдэглэл бөглөх, олон сонголттой, хэлэлцүүлэг, лекц."),
    "reading": ("Three timed passages (20 minutes each), 40 questions: True/False/Not Given, Yes/No/Not Given, multiple choice and completion.", "Хугацаатай 3 эх (тус бүр 20 минут), 40 асуулт: True/False/Not Given, Yes/No/Not Given, олон сонголттой, бөглөх."),
    "writing": ("Task 1 (20 minutes, 150 words) and Task 2 (40 minutes, 250 words).", "Task 1 (20 минут, 150 үг) болон Task 2 (40 минут, 250 үг)."),
    "speaking": ("Part 1 interview (about 5 minutes) and Parts 2 and 3: long turn plus discussion (about 9 minutes).", "1-р хэсэг ярилцлага (ойролцоогоор 5 минут), 2-3-р хэсэг: урт хариулт ба хэлэлцүүлэг (ойролцоогоор 9 минут)."),
}


def make_test(set_no, skill, parts):
    parts = finish(parts)
    name, name_mn = SKILL_TITLE[skill]
    for i, p in enumerate(parts):
        p.setdefault("title", f"Part {i + 1}")
    return {"slug": f"set-{set_no:02d}-{skill}", "skill": skill, "title": f"Set {set_no} · {name}", "title_mn": f"Багц {set_no} · {name_mn}",
            "minutes": sum(p["minutes"] for p in parts), "order_index": set_no, "description": DESC[skill][0], "description_mn": DESC[skill][1],
            "content": {"set": set_no, "parts": parts}}
