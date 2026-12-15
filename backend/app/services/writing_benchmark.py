"""Benchmarks for IELTS Writing feedback: how a Band 7-8 answer is built, and whether a Task 1 answer reports the figure correctly.

Provenance: the structural profile below was measured on public Band 7-7.5 sample answers (paragraph count, paragraph roles, length,
sentence length, linking). Only measurements are kept: no text from those samples is stored or shown."""
import re

# Structural profile of Band 7-8 answers (ranges, not single values).
BENCHMARK = {
    1: {"words": (170, 230), "paragraphs": (3, 4), "sentence_words": (14, 24),
        "needs": ["overview", "figures", "comparison"],
        "roles_en": "Intro (what the figure shows) -> overview (2-3 main trends) -> two body paragraphs with grouped figures and comparisons.",
        "roles_mn": "Оршил (зураг юуг харуулж байна) -> ерөнхий дүгнэлт (2-3 гол чиг хандлага) -> тоо баримтыг бүлэглэн харьцуулсан 2 үндсэн догол мөр."},
    2: {"words": (280, 360), "paragraphs": (4, 5), "sentence_words": (16, 26),
        "needs": ["position_early", "example", "conclusion", "linking"],
        "roles_en": "Intro (paraphrase + position) -> 2 body paragraphs (one idea each, with an example) -> short conclusion repeating the position.",
        "roles_mn": "Оршил (асуултыг өөрөөр хэлж, байр сууриа илэрхийлэх) -> 2 үндсэн догол мөр (тус бүр нэг санаа ба жишээтэй) -> байр суурийг давтсан богино дүгнэлт."},
}
OVERVIEW_RX = re.compile(r"\b(overall|in general|generally|as a whole|in summary|to summari[sz]e|it is clear that|it can be seen that|the most noticeable|the main trend|the key|the most striking)\b", re.I)
COMPARE_RX = re.compile(r"\b(whereas|while|compared (with|to)|in contrast|by contrast|higher than|lower than|more than|less than|than|similarly|both|the same as|unlike)\b", re.I)
CONCLUSION_RX = re.compile(r"\b(in conclusion|to conclude|in summary|to sum up|overall|all in all)\b", re.I)
POSITION_RX = re.compile(r"\b(i (strongly |partly |completely |totally )?(agree|disagree|believe|think|feel)|in my (opinion|view)|this essay (will|argues)|i would argue|i am of the opinion)\b", re.I)
EXAMPLE_RX = re.compile(r"\b(for example|for instance|such as|e\.g\.|a good example|take .* for example)\b", re.I)
LINKING_RX = re.compile(r"\b(firstly|secondly|moreover|furthermore|in addition|however|on the other hand|as a result|therefore|for example|for instance|in conclusion|whereas|although)\b", re.I)
SEQUENCE_RX = re.compile(r"\b(first|firstly|then|next|after that|following this|finally|subsequently|once|before|after|at this stage|the final stage)\b", re.I)
FOLLOW_RX = re.compile(r"\s*(it|this|that|they|these|those|by|in|then|after|later|however|but|while|whereas|over|from|at|during|until|its|their|the figure|the number|the percentage)\b", re.I)
NUM_RX = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)?")


def _paragraphs(text: str) -> list[str]:
    return [p for p in re.split(r"\n\s*\n|\n", text.strip()) if p.strip()]


def _sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def structure_report(text: str, task: int, part: dict | None = None) -> dict:
    """Compare the answer's build with the Band 7-8 profile. Each check is ok/fix; nothing here is an exam mark."""
    b = BENCHMARK[2 if task == 2 else 1]
    words = re.findall(r"[A-Za-z']+", text)
    paras = _paragraphs(text)
    sents = _sentences(text)
    avg = len(words) / len(sents) if sents else 0
    checks = []

    def add(key, ok, en, mn):
        checks.append({"key": key, "ok": bool(ok), "en": en, "mn": mn})

    lo, hi = b["words"]
    add("length", lo <= len(words) <= hi * 1.25, f"Length: {len(words)} words (Band 7-8 answers are usually {lo}-{hi}).", f"Урт: {len(words)} үг (7-8 оноотой хариулт ихэвчлэн {lo}-{hi} үгтэй).")
    pl, ph = b["paragraphs"]
    add("paragraphs", pl <= len(paras) <= ph + 1, f"Paragraphs: {len(paras)} (aim for {pl}-{ph}).", f"Догол мөр: {len(paras)} (зорилт {pl}-{ph}).")
    sl, sh = b["sentence_words"]
    add("sentences", sl - 3 <= avg <= sh + 4, f"Average sentence length: {avg:.0f} words (aim for {sl}-{sh}).", f"Өгүүлбэрийн дундаж урт: {avg:.0f} үг (зорилт {sl}-{sh}).")
    if task == 1:
        kind = (part or {}).get("kind", "chart")
        add("overview", OVERVIEW_RX.search(text), "Include a clear overview of the main trends or changes.", "Гол чиг хандлага, өөрчлөлтийн ерөнхий дүгнэлтийг тодорхой бич.")
        if kind == "chart":
            add("figures", len(NUM_RX.findall(text)) >= 4, "Support the main points with specific figures from the data.", "Гол санаагаа өгөгдлийн тодорхой тоогоор батал.")
        if kind in ("chart", "plan"):
            add("comparison", COMPARE_RX.search(text), "Compare items or periods (whereas, higher than, in contrast).", "Зүйлс, хугацааг харьцуул (whereas, higher than, in contrast).")
        if kind == "process":
            add("sequence", len(SEQUENCE_RX.findall(text)) >= 3, "Link the stages in order (first, then, next, finally).", "Үе шатуудыг дарааллаар нь холбо (first, then, next, finally).")
    else:
        first = " ".join(paras[0].split()[:60]) if paras else ""
        add("position_early", POSITION_RX.search(first) or POSITION_RX.search(text[:400]), "State your position clearly in the introduction.", "Байр сууриа оршилд тодорхой илэрхийл.")
        add("example", EXAMPLE_RX.search(text), "Support each main idea with an example.", "Гол санаа бүрийг жишээгээр батал.")
        add("conclusion", CONCLUSION_RX.search(paras[-1]) if paras else False, "End with a short conclusion that repeats your position.", "Байр суурийг давтсан богино дүгнэлтээр төгсгө.")
        add("linking", len(set(m.group(0).lower() for m in LINKING_RX.finditer(text))) >= 4, "Use at least four different linking phrases.", "Дор хаяж дөрвөн өөр холбоос хэллэг хэрэглэ.")
    return {"checks": checks, "ok": sum(c["ok"] for c in checks), "total": len(checks), "profile_en": b["roles_en"], "profile_mn": b["roles_mn"]}


def data_report(text: str, part: dict) -> dict | None:
    """Did a Task 1 answer report the figure correctly? Uses the part's key points (each: every pattern must match in one sentence)
    and the list of numbers that appear in the figure."""
    points = part.get("key_points")
    if not points:
        return None
    sents = _sentences(text)
    covered, missed = [], []
    for kp in points:
        pats = [re.compile(p, re.I) for p in kp["all"]]
        # a feature may be named in one sentence and described in the next ("Coal was ... 52%. By 2023 it was only 12%.")
        windows = sents + [f"{a} {b}" for a, b in zip(sents, sents[1:]) if FOLLOW_RX.match(b)]
        hit = any(all(p.search(w) for p in pats) for w in windows)
        (covered if hit else missed).append(kp)
    base = [n for n in part.get("figure_numbers", []) if isinstance(n, (int, float))]
    nums = {str(n) for n in base}
    if 0 < len(base) <= 20:  # sums and differences of two figures are legitimate calculations, not mistakes
        for i, a in enumerate(base):
            for j, b in enumerate(base):
                nums.update({str(a + b), str(abs(a - b))})
        nums = {n[:-2] if n.endswith(".0") else n for n in nums}
    wrong = []
    if nums:
        for m in NUM_RX.finditer(text):
            n = m.group(0).replace(",", "")
            if n.endswith(".0"):
                n = n[:-2]
            # only count numbers that look like data values (not years, list numbers or tiny counts)
            if n in nums or len(n) == 4 and n.isdigit() and 1900 <= int(n) <= 2100:
                continue
            if n.isdigit() and int(n) <= 3:
                continue
            if n not in wrong:
                wrong.append(n)
    return {"coverage": len(covered) / len(points), "covered": [c["id"] for c in covered], "missed": missed, "wrong_numbers": wrong[:6],
            "overview": bool(OVERVIEW_RX.search(text)), "sequence": bool(SEQUENCE_RX.search(text))}
