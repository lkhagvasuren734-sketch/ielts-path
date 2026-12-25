"""Practice IELTS tests: serve a test without its answer key, grade a submission, estimate a band and keep the review."""
import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session, defer

from app.core.errors import AppError, not_found
from app.models import IeltsAudio, IeltsTest, IeltsTestAttempt, User
from app.services import answer_diagnosis, grading, text_notes
from app.services.activity import record_activity
from app.services.writing_benchmark import data_report, structure_report
from app.services.writing_rubric import score_writing

SKILLS = ("listening", "reading", "writing", "speaking")
KEYED = {"mcq", "tfng", "ynng", "matching"}
TYPE_LABEL = {
    "gap_fill": ("Form / sentence completion", "Бөглөх (маягт, өгүүлбэр)"), "short": ("Short answer", "Богино хариулт"),
    "mcq": ("Multiple choice", "Олон сонголттой"), "tfng": ("True / False / Not Given", "Үнэн / Худал / Дурдаагүй"),
    "ynng": ("Yes / No / Not Given", "Тийм / Үгүй / Дурдаагүй"), "matching": ("Matching", "Тааруулах"),
    "multi": ("Choose two answers", "Хоёр хариулт сонгох"),
}
# One thing to do next time for each question type. IELTS pages are in English for everyone.
TYPE_ADVICE = {
    "gap_fill": "Before you read or listen, decide what each gap needs: a name, a number, a noun, a verb. Afterwards check the spelling and the plural -s.",
    "short": "Underline the question word (who, when, how many) and answer only that. Keep to the word limit.",
    "mcq": "For each option you reject, name the word that makes it wrong. If you can't, look again before you move on.",
    "tfng": "Find the sentence that proves your answer. Same meaning is True, opposite meaning is False, no such sentence is Not Given.",
    "ynng": "Look for what the writer thinks, not for the facts. If the writer gives no opinion on it, the answer is Not Given.",
    "matching": "Read for the idea of the whole paragraph or speaker. A word that appears in both places is often there to mislead you.",
    "multi": "Test every option against the text or recording, then choose two. Don't stop when the first one fits.",
}
# Approximate raw-score -> band conversion for a 40-question test (Academic Reading / Listening). Estimates only.
_LISTENING = [(39, 9), (37, 8.5), (35, 8), (32, 7.5), (30, 7), (26, 6.5), (23, 6), (18, 5.5), (16, 5), (13, 4.5), (10, 4), (7, 3.5), (5, 3), (3, 2.5)]
_READING = [(39, 9), (37, 8.5), (35, 8), (33, 7.5), (30, 7), (27, 6.5), (23, 6), (19, 5.5), (15, 5), (13, 4.5), (10, 4), (7, 3.5), (5, 3), (3, 2.5)]


def raw_to_band(skill: str, correct: int, total: int) -> float:
    if not total:
        return 0.0
    scaled = round(correct * 40 / total)
    for need, band in (_LISTENING if skill == "listening" else _READING):
        if scaled >= need:
            return float(band)
    return 2.0


def _half(x: float) -> float:
    return max(0.0, min(9.0, round(x * 2) / 2))


def _public(test: IeltsTest, audio_parts: set[int] | None = None) -> dict:
    audio_parts = audio_parts or set()
    parts = []
    for i, p in enumerate(test.content.get("parts", [])):
        q = [{k: v for k, v in item.items() if k not in ("answer", "explanation", "explanation_mn")} for item in p.get("questions", [])]
        parts.append({**{k: v for k, v in p.items() if k not in ("questions", "transcript", "voices", "key_points", "figure_numbers", "model_answer")}, "index": i, "questions": q,
                      "has_audio": bool(p.get("transcript")),
                      "has_file": i in audio_parts})
    return {"slug": test.slug, "skill": test.skill, "title": test.title, "title_mn": test.title_mn, "description": test.description,
            "description_mn": test.description_mn, "minutes": test.minutes, "parts": parts,
            "question_count": sum(len(p["questions"]) for p in parts)}


_summaries: dict[uuid.UUID, tuple] = {}  # test id -> (updated_at, question count, minutes per part)


def _summary(db: Session, tests: list[IeltsTest]) -> dict[uuid.UUID, tuple]:
    """Question counts for the list. Reading every full test (texts, transcripts, keys) on each visit is slow, so the
    counts are kept until the test changes."""
    stale = [t.id for t in tests if t.id not in _summaries or _summaries[t.id][0] != t.updated_at]
    if stale:
        for tid, changed, content in db.execute(select(IeltsTest.id, IeltsTest.updated_at, IeltsTest.content).where(IeltsTest.id.in_(stale))):
            parts = content.get("parts", [])
            _summaries[tid] = (changed, sum(len(p.get("questions", [])) for p in parts) or len(parts), [p.get("minutes") for p in parts])
    return _summaries


def list_tests(db: Session, user: User) -> list[dict]:
    tests = db.scalars(select(IeltsTest).where(IeltsTest.is_published.is_(True)).order_by(IeltsTest.skill, IeltsTest.order_index)
                       .options(defer(IeltsTest.content))).all()
    summary = _summary(db, tests)
    attempts = db.execute(select(IeltsTestAttempt.id, IeltsTestAttempt.test_id, IeltsTestAttempt.band)
                          .where(IeltsTestAttempt.user_id == user.id).order_by(IeltsTestAttempt.created_at)).all()
    by_test: dict[uuid.UUID, list] = {}
    for a in attempts:
        by_test.setdefault(a.test_id, []).append(a)
    out = []
    for t in tests:
        mine = by_test.get(t.id, [])
        bands = [a.band for a in mine if a.band is not None]
        out.append({"slug": t.slug, "skill": t.skill, "title": t.title, "title_mn": t.title_mn, "description": t.description,
                    "description_mn": t.description_mn, "minutes": t.minutes,
                    "question_count": summary[t.id][1],
                    "part_minutes": summary[t.id][2], "attempts": len(mine), "best_band": max(bands) if bands else None,
                    "last_attempt_id": mine[-1].id if mine else None})
    return out


def _get(db: Session, slug: str) -> IeltsTest:
    t = db.scalar(select(IeltsTest).where(IeltsTest.slug == slug, IeltsTest.is_published.is_(True)))
    if t is None:
        raise not_found("Test")
    return t


def get_test(db: Session, slug: str) -> dict:
    t = _get(db, slug)
    have = set(db.scalars(select(IeltsAudio.part_index).where(IeltsAudio.test_id == t.id)))
    return _public(t, have)


def audio_script(db: Session, slug: str, part: int) -> dict:
    t = _get(db, slug)
    parts = t.content.get("parts", [])
    if part < 0 or part >= len(parts) or not parts[part].get("transcript"):
        raise not_found("Audio")
    lines = []
    for raw in parts[part]["transcript"].splitlines():
        raw = raw.strip()
        if raw:
            speaker, sep, text = raw.partition(":") if ":" in raw[:30] else ("", "", raw)
            lines.append({"speaker": speaker.strip() or None, "text": (text if sep else raw).strip()})
    return {"lines": lines}


def _check(q: dict, given: str) -> bool:
    given = (given or "").strip()
    if not given:
        return False
    ans = q.get("answer") or {}
    if q["type"] == "multi":
        return given.lower() in {str(k).lower() for k in ans.get("keys", [])}
    if q["type"] in KEYED:
        return given.lower() == str(ans.get("key", "")).lower()
    return grading.normalize(given) in {grading.normalize(a) for a in ans.get("accepted", [])}


def _shown(q: dict, value: str | None) -> str | None:
    if not value:
        return None
    if q["type"] in KEYED or q["type"] == "multi":
        opt = next((o for o in q.get("options", []) if str(o["key"]).lower() == value.lower()), None)
        if opt:
            return opt["text"]
        return {"true": "True", "false": "False", "not given": "Not Given", "yes": "Yes", "no": "No"}.get(value.lower(), value)
    return value


def _diagnose(q: dict, given: str, correct: str, recording: bool) -> dict | None:
    if q["type"] in ("tfng", "ynng"):
        return (answer_diagnosis.diagnose_not_given(_shown(q, given), _shown(q, correct), recording) if given.strip()
                else answer_diagnosis.diagnose("", [correct]))
    if q["type"] in KEYED or q["type"] == "multi":
        return None if given.strip() else answer_diagnosis.diagnose("", [correct])
    return answer_diagnosis.diagnose(given, (q.get("answer") or {}).get("accepted", []), q.get("prompt", ""))


def _grade_objective(test: IeltsTest, answers: dict[str, str]) -> dict:
    questions, per_part, per_type, multi_seen = [], [], {}, {}
    kinds: list[str | None] = []
    correct_total = total = 0
    for pi, p in enumerate(test.content["parts"]):
        pc = pt = 0
        for q in p.get("questions", []):
            given = str(answers.get(str(q["n"]), "") or "")
            ok = _check(q, given)
            if q["type"] == "multi":  # "choose two": each correct letter scores once, a repeated letter does not
                seen = multi_seen.setdefault(q.get("group"), set())
                ok = ok and given.lower() not in seen
                seen.add(given.lower())
            pt += 1
            pc += int(ok)
            t = per_type.setdefault(q["type"], [0, 0])
            t[0] += int(ok)
            t[1] += 1
            ans = q.get("answer") or {}
            correct = (ans.get("key") if q["type"] in KEYED
                       else ", ".join(ans.get("keys", [])) if q["type"] == "multi" else (ans.get("accepted") or [""])[0])
            diagnosis = None if ok else _diagnose(q, given, str(correct), bool(p.get("transcript")))
            kinds += [] if ok else [(diagnosis or {}).get("kind")]
            questions.append({"diagnosis": diagnosis, "n": q["n"], "part": pi, "type": q["type"], "prompt": q["prompt"], "your_answer": _shown(q, given) if given else None,
                              "correct_answer": _shown(q, str(correct)), "is_correct": ok, "explanation": q.get("explanation"),
                              "explanation_mn": q.get("explanation_mn")})
        per_part.append({"title": p.get("title"), "correct": pc, "total": pt})
        correct_total += pc
        total += pt
    types = [{"type": k, "label": TYPE_LABEL.get(k, (k, k))[0], "label_mn": TYPE_LABEL.get(k, (k, k))[1], "correct": v[0], "total": v[1],
              "advice": TYPE_ADVICE.get(k)}
             for k, v in per_type.items()]
    return {"raw": correct_total, "total": total, "parts": per_part, "types": types, "questions": questions, "focus": answer_diagnosis.focus(kinds),
            "percent": round(100 * correct_total / total) if total else 0}


# ---------- writing and speaking: automatic estimate from the rubric ----------

def _crit_band(pct: float) -> float:
    return _half(2.5 + pct / 100 * 5.5)


TIPS = {
    "task": ("Cover every part of the task and reach the minimum length.", "Даалгаврын бүх хэсгийг хамааруулж, доод хэмжээний үгтэй бич."),
    "cohesion": ("Use a wider range of linking words (however, as a result, whereas).", "Холбоос үгсийг илүү олон төрлөөр хэрэглэ (however, as a result, whereas)."),
    "vocabulary": ("Use more precise topic words and avoid repeating the same ones.", "Сэдвийн үгсийг илүү нарийвчлалтай хэрэглэж, нэг үгийг давтахаас зайлсхий."),
    "grammar": ("Check sentence endings, articles and verb forms; add complex sentences.", "Өгүүлбэрийн төгсгөл, артикль, үйл үгийн хэлбэрийг шалгаж, нийлмэл өгүүлбэр нэм."),
}
FLAG_TXT = {"off_topic": ("The answer does not address the topic enough.", "Хариулт сэдэвтэйгээ хангалттай холбогдохгүй байна."),
            "repetitive": ("Too much repetition of phrases or sentences.", "Хэллэг, өгүүлбэр хэт давтагдсан байна."),
            "copied_prompt": ("Too much of the task wording was copied.", "Даалгаврын үгийг хэт их хуулсан байна.")}


def _assess_text(text: str, prompt: str, min_words: int, speaking: bool) -> dict:
    r = score_writing(text, min_words, prompt=prompt)
    c = r["criteria"]
    flags = list(r.get("flags", []))
    task_pct = c.get("task", 0) * 0.6 + c.get("relevance", c.get("task", 0)) * 0.4
    names = ("fluency", "lexical", "grammar") if speaking else ("task", "coherence", "lexical", "grammar")
    bands = ({"fluency": _crit_band(c["task"] * 0.5 + c["cohesion"] * 0.5), "lexical": _crit_band(c["vocabulary"]), "grammar": _crit_band(c["grammar"])}
             if speaking else
             {"task": _crit_band(task_pct), "coherence": _crit_band(c["cohesion"]), "lexical": _crit_band(c["vocabulary"]), "grammar": _crit_band(c["grammar"])})
    overall = sum(bands[n] for n in names) / len(names)
    if "off_topic" in flags:
        overall = min(overall, 4.5)
    if "repetitive" in flags:
        overall -= 0.5
    if r["word_count"] < min_words:
        overall = min(overall, 5.0 if r["word_count"] >= min_words * 0.7 else 4.0)
    overall = _half(overall)
    weak = sorted(((c.get(k, 0), k) for k in ("task", "cohesion", "vocabulary", "grammar")))[:2]
    tips = [{"en": TIPS[k][0], "mn": TIPS[k][1]} for v, k in weak if v < 70]
    tips += [{"en": FLAG_TXT[f][0], "mn": FLAG_TXT[f][1]} for f in flags if f in FLAG_TXT]
    own = text_notes.notes(text, prompt=prompt, min_words=min_words, speaking=speaking)
    return {"band": overall, "bands": bands, "words": r["word_count"], "flags": flags, "tips": tips, "notes": own, "linkers": r.get("linkers_used", [])}


def _benchmark(a: dict, text: str, part: dict) -> None:
    """Add the Band 7-8 structure check and, for Task 1, the check against the figure's data; the data check can lower the Task Achievement band."""
    task = 2 if part.get("task") == 2 else 1
    a["structure"] = structure_report(text, task, part)
    d = data_report(text, part) if task == 1 else None
    if d is None:
        return
    pct = max(0.0, min(100.0, d["coverage"] * 100 - 5 * min(3, len(d["wrong_numbers"])) + (10 if d["overview"] else -10)))
    old = a["bands"].get("task", 0.0)
    old_pct = max(0.0, (old - 2.5) / 5.5 * 100)
    new = _crit_band(0.4 * old_pct + 0.6 * pct)
    a["bands"]["task"] = new
    a["band"] = _half(a["band"] + (new - old) / 4)
    a["data"] = {"coverage": round(d["coverage"], 2), "covered": [{"en": c["en"], "mn": c["mn"]} for c in part["key_points"] if c["id"] in d["covered"]],
                 "missed": [{"en": m["en"], "mn": m["mn"]} for m in d["missed"]], "wrong_numbers": d["wrong_numbers"], "overview": d["overview"]}
    for m in d["missed"][:3]:
        a["tips"].append({"en": f"Report this feature of the figure: {m['en']}.", "mn": f"Зургийн энэ онцлогийг дүрсэл: {m['mn']}."})
    if not d["overview"]:
        a["tips"].append({"en": "Add an overview sentence (Overall, ...) that names the main trends.", "mn": "Гол чиг хандлагыг нэрлэсэн ерөнхий дүгнэлт (Overall, ...) нэм."})
    if d["wrong_numbers"]:
        a["tips"].append({"en": "Check these numbers against the figure: " + ", ".join(d["wrong_numbers"]) + ".", "mn": "Эдгээр тоог зурагтай дахин тулга: " + ", ".join(d["wrong_numbers"]) + "."})


def _grade_writing(test: IeltsTest, answers: dict[str, str]) -> dict:
    tasks, weights = [], []
    for i, p in enumerate(test.content["parts"]):
        text = str(answers.get(str(i), "") or "").strip()
        mw = int(p.get("min_words", 150))
        if not text:
            a = {"band": 0.0, "bands": {}, "words": 0, "flags": [], "tips": [{"en": "No answer was written for this task.", "mn": "Энэ даалгаварт хариулт бичээгүй байна."}], "linkers": []}
        else:
            a = _assess_text(text, p.get("prompt", ""), mw, False)
            _benchmark(a, text, p)
        tasks.append({"title": p.get("title"), "prompt": p.get("prompt"), "min_words": mw, "text": text, "model_answer": p.get("model_answer"), **a})
        weights.append(2 if p.get("task") == 2 else 1)
    overall = _half(sum(t["band"] * w for t, w in zip(tasks, weights)) / sum(weights)) if tasks else 0.0
    return {"band": overall, "tasks": tasks}


def _grade_speaking(test: IeltsTest, answers: dict[str, str]) -> dict:
    items, bands = [], []
    for pi, p in enumerate(test.content["parts"]):
        for qi, prompt in enumerate(p.get("prompts", [])):
            text = str(answers.get(f"{pi}-{qi}", "") or "").strip()
            per = p.get("prompt_min_words") or []
            mw = int(per[qi] if qi < len(per) else p.get("min_words", 40))
            a = _assess_text(text, prompt, mw, True) if text else {"band": 0.0, "bands": {}, "words": 0, "flags": [], "tips": [{"en": "No answer was given.", "mn": "Хариулт өгөөгүй байна."}], "linkers": []}
            items.append({"part": p.get("part"), "title": p.get("title"), "prompt": prompt, "text": text, "min_words": mw, **a})
            if text:
                bands.append(a["band"])
    answered = len(bands)
    overall = _half(sum(bands) / answered * min(1.0, answered / max(1, len(items)) + 0.25)) if answered else 0.0
    return {"band": overall, "tasks": items}


def submit(db: Session, user: User, slug: str, answers: dict[str, str], seconds: int | None) -> dict:
    test = _get(db, slug)
    answers = {str(k): str(v)[:6000] for k, v in (answers or {}).items()}
    if not any(v.strip() for v in answers.values()):
        raise AppError("empty_attempt", "Answer at least one question first", 422, "Дор хаяж нэг асуултад хариулна уу")
    if test.skill in ("listening", "reading"):
        res = _grade_objective(test, answers)
        res["band"] = raw_to_band(test.skill, res["raw"], res["total"])
    elif test.skill == "writing":
        res = _grade_writing(test, answers)
    else:
        res = _grade_speaking(test, answers)
    res["skill"] = test.skill
    res["estimate"] = True
    attempt = IeltsTestAttempt(user_id=user.id, test_id=test.id, answers=answers, result=res, band=res["band"], seconds_used=seconds)
    db.add(attempt)
    db.flush()
    record_activity(db, user, minutes=max(1, round((seconds or 60) / 60)), lessons_completed=0,
                    questions_answered=res.get("total") or len(res.get("tasks", [])))
    db.commit()
    return attempt_view(db, attempt, test)


def attempt_view(db: Session, a: IeltsTestAttempt, test: IeltsTest | None = None) -> dict:
    test = test or db.get(IeltsTest, a.test_id)
    return {"id": a.id, "test": {"slug": test.slug, "skill": test.skill, "title": test.title, "title_mn": test.title_mn},
            "band": a.band, "seconds_used": a.seconds_used, "created_at": a.created_at, "result": a.result}


def get_attempt(db: Session, user: User, attempt_id: uuid.UUID) -> dict:
    a = db.get(IeltsTestAttempt, attempt_id)
    if a is None or a.user_id != user.id:
        raise not_found("Attempt")
    return attempt_view(db, a)


def history(db: Session, user: User) -> list[dict]:
    rows = db.execute(select(IeltsTestAttempt, IeltsTest).join(IeltsTest, IeltsTest.id == IeltsTestAttempt.test_id)
                      .where(IeltsTestAttempt.user_id == user.id).order_by(IeltsTestAttempt.created_at.desc()).limit(50)).all()
    out = []
    for a, t in rows:
        r = a.result or {}
        out.append({"id": a.id, "slug": t.slug, "skill": t.skill, "title": t.title, "title_mn": t.title_mn, "band": a.band,
                    "raw": r.get("raw"), "total": r.get("total"), "created_at": a.created_at})
    return out
