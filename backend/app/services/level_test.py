"""The level test: four short parts (reading, listening, writing, speaking), one try a day.

Reading and listening are ordered A1 -> C2 with two questions per level. A level counts as passed when both questions are
right, and the skill level is the last level in an unbroken run of passed levels: A1-B1 right, B2 and C1 wrong, C2 right
(a lucky guess) is still B1. Writing and speaking are estimated from the text with the automatic rubric, so the result
is always labelled as an estimate."""
import hashlib
import re
import uuid
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.errors import AppError, not_found
from app.models import LevelTestAttempt, SpeechClip, User
from app.models.enums import CEFRLevel
from app.seed import level_test_data as D
from app.services import tts
from app.services.access import utcnow
from app.services.profile import get_or_create_profile
from app.services.writing_rubric import LINKERS, SUBORDINATORS, score_writing

TZ = ZoneInfo("Asia/Ulaanbaatar")
LEVELS = D.LEVELS
SECTION_MINUTES = 15
DISCLAIMER_EN = ("This placement test does not measure your level with 100% reliability. It is short and is meant to check your "
                 "general knowledge and give you a starting point.")
DISCLAIMER_MN = ("Энэхүү түвшин тогтоох шалгалт нь таны түвшинг 100% найдвартай үнэлэхгүй бөгөөд таны ерөнхий мэдлэгийг шалгах зорилготой болно. "
                 "Шалгалт богино хугацаанд сурагчийн түвшнийг тогтооход чиглэсэн.")
LEVEL_LABEL = {0: "Below A1"} | {i + 1: lv for i, lv in enumerate(LEVELS)}


def _day(dt: datetime) -> str:
    return dt.astimezone(TZ).date().isoformat()


def _attempts(db: Session, user: User) -> list[LevelTestAttempt]:
    return list(db.scalars(select(LevelTestAttempt).where(LevelTestAttempt.user_id == user.id).order_by(LevelTestAttempt.started_at)))


def status(db: Session, user: User) -> dict:
    rows = _attempts(db, user)
    today = _day(utcnow())
    todays = [a for a in rows if _day(a.started_at) == today]
    open_ = next((a for a in todays if a.status == "in_progress"), None)
    done_today = any(a.status == "submitted" for a in todays)
    last = next((a for a in reversed(rows) if a.status == "submitted"), None)
    nxt = (datetime.now(TZ).replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)) if done_today else None
    return {"available": not done_today, "in_progress": str(open_.id) if open_ else None, "next_available_at": nxt,
            "last_result_id": str(last.id) if last else None, "attempts": sum(1 for a in rows if a.status == "submitted"),
            "section_minutes": SECTION_MINUTES}


def _audio_key(script: str) -> str:
    return hashlib.sha256(("lt|" + tts.script_hash({"transcript": script, "parser": 2})).encode()).hexdigest()


def _has_clip(db: Session, keys: list[str]) -> set[str]:
    return set(db.scalars(select(SpeechClip.key).where(SpeechClip.key.in_(keys))).all()) if keys else set()


def _opts(q: dict) -> list[dict]:
    return [{"key": "abcdef"[i], "text": t} for i, t in enumerate(q["options"] or [])]


def public_content(db: Session, variant: int) -> dict:
    reading = [{"id": f"r{i}", "text": text, "questions": [{"id": f"r{i}q{j}", "prompt": q["prompt"], "options": _opts(q)} for j, q in enumerate(qs)]}
               for i, (_lv, text, qs) in enumerate(D.READING[variant])]
    keys = [_audio_key(sc) for _lv, sc, _q in D.LISTENING[variant]]
    have = _has_clip(db, keys)
    listening = []
    for i, (_lv, sc, qs) in enumerate(D.LISTENING[variant]):
        item = {"id": f"l{i}", "audio": keys[i], "has_audio": keys[i] in have,
                "questions": [{"id": f"l{i}q{j}", "prompt": q["prompt"], "options": _opts(q)} for j, q in enumerate(qs)]}
        if keys[i] not in have:  # no studio-quality file yet: the browser reads the turns
            item["turns"] = [{"speaker": s, "text": t} for s, t in tts.parse_script(sc)]
        listening.append(item)
    return {"variant": variant, "section_minutes": SECTION_MINUTES, "reading": reading, "listening": listening,
            "writing": {"prompt": D.WRITING[variant]["prompt"], "prompt_mn": D.WRITING[variant]["prompt_mn"], "min_words": D.WRITING[variant]["min_words"]},
            "speaking": [{"prompt": p, "prompt_mn": m} for p, m in zip(D.SPEAKING[variant], D.SPEAKING_MN[variant])]}


def start(db: Session, user: User) -> LevelTestAttempt:
    rows = _attempts(db, user)
    today = _day(utcnow())
    todays = [a for a in rows if _day(a.started_at) == today]
    if any(a.status == "submitted" for a in todays):
        raise AppError("daily_limit", "You can take the level test once a day. Please come back tomorrow.", 409,
                       "Түвшин тогтоох шалгалтыг өдөрт нэг удаа өгнө. Маргааш дахин оролдоно уу.")
    for a in rows:
        if a.status == "in_progress" and _day(a.started_at) == today:
            return a
        if a.status == "in_progress":
            a.status = "expired"
    a = LevelTestAttempt(user_id=user.id, variant=sum(1 for r in rows if r.status == "submitted") % len(D.READING), status="in_progress",
                         answers={}, result={})
    db.add(a)
    db.commit()
    db.refresh(a)
    return a


def get_attempt(db: Session, user: User, attempt_id: uuid.UUID) -> LevelTestAttempt:
    a = db.get(LevelTestAttempt, attempt_id)
    if a is None or a.user_id != user.id:
        raise not_found("Attempt")
    return a


# ---------- grading ----------
def _grade_mcq(items: list, given: dict, prefix: str) -> list[dict]:
    """Per level: how many of the two questions are right, plus the details needed for feedback."""
    out = []
    for i, (lv, _text, qs) in enumerate(items):
        det = []
        for j, q in enumerate(qs):
            key = (given or {}).get(f"{prefix}{i}q{j}")
            idx = "abcdef".index(key) if isinstance(key, str) and key in "abcdef" and len(key) == 1 and "abcdef".index(key) < len(q["options"]) else None
            yours = q["options"][idx] if idx is not None else None
            det.append({"prompt": q["prompt"], "yours": yours, "answer": q["answer"], "correct": yours == q["answer"], "why": q["why"]})
        out.append({"level": lv, "correct": sum(d["correct"] for d in det), "questions": det})
    return out


def _level_from_passes(rows: list[dict]) -> tuple[int, bool]:
    n = 0
    for r in rows:
        if r["correct"] == len(r["questions"]):
            n += 1
        else:
            return n, r["correct"] >= 1  # borderline: the next level was half right
    return n, False


def _writing_index(text: str, min_words: int, prompt: str) -> tuple[int, dict]:
    rub = score_writing(text or "", min_words, None, prompt=prompt)
    s, n = rub["score"], rub["word_count"]
    idx = 0 if s < 15 else 1 if s < 30 else 2 if s < 45 else 3 if s < 58 else 4 if s < 70 else 5 if s < 80 else 6
    words = re.findall(r"[A-Za-z']+", text or "")
    long_ratio = sum(1 for w in words if len(w) >= 8) / len(words) if words else 0
    linkers = rub.get("linkers_used") or []
    advanced = [l for l in linkers if l in LINKERS["advanced"] or l in LINKERS["intermediate"]]
    # A short, tidy text with everyday words is not evidence of C1/C2: the top levels need range as well as accuracy.
    if idx >= 5 and not (long_ratio >= 0.12 and len(advanced) >= 3):
        idx = 4
    if idx >= 4 and not (long_ratio >= 0.08 and len(advanced) >= 2):
        idx = 3
    if n < 25:
        idx = min(idx, 1)
    elif n < 45:
        idx = min(idx, 2)
    rub["long_word_ratio"] = round(long_ratio, 3)
    return idx, rub


def _speaking_eval(answers: list[str]) -> tuple[int, dict]:
    """Transcripts from speech recognition have no capitals or full stops, so the written rubric would misjudge them.
    This looks at how much was said, how varied the words are, and how ideas are connected and developed."""
    texts = [(a or "").strip() for a in answers]
    words = [re.findall(r"[A-Za-z']+", t.lower()) for t in texts]
    allw = [w for ws in words for w in ws]
    n = len(allw)
    answered = sum(1 for ws in words if len(ws) >= 8)
    per = [len(ws) for ws in words]
    ttr = len(set(allw[:150])) / len(allw[:150]) if allw else 0
    long_ratio = sum(1 for w in allw if len(w) >= 7) / n if n else 0
    joined = " " + " ".join(allw) + " "
    basic = sum(1 for l in LINKERS["basic"] if f" {l} " in joined)
    inter = sum(1 for l in LINKERS["intermediate"] if f" {l} " in joined)
    sub = sum(joined.count(f" {w} ") for w in SUBORDINATORS)
    elaboration = min(1.0, n / 150)
    variety = min(1.0, max(0.0, (ttr - 0.35) / 0.35) * 0.7 + min(1.0, long_ratio / 0.15) * 0.3)
    connect = min(1.0, basic * 0.1 + inter * 0.3)
    complexity = min(1.0, sub / max(6, n / 25))
    score = (elaboration * 0.4 + variety * 0.2 + connect * 0.2 + complexity * 0.2) * 100
    if answered < 2:
        score = min(score, 30)
    idx = 0 if n < 8 else 1 if score < 20 else 2 if score < 33 else 3 if score < 48 else 4 if score < 62 else 5 if score < 76 else 6
    return idx, {"score": round(score, 1), "word_count": n, "words_per_answer": per, "answered": answered, "elaboration": round(elaboration * 100),
                 "variety": round(variety * 100), "connectives": round(connect * 100), "complexity": round(complexity * 100)}


# ---------- feedback text ----------
DESCR = {  # what a learner at this level can do with texts / recordings
    "reading": {1: ("very short, simple texts about personal details", "маш богино, энгийн, хувийн мэдээлэлтэй бичвэр"),
                2: ("short notices and emails with practical information", "практик мэдээлэлтэй богино зар, имэйл"),
                3: ("the main points and practical details of familiar topics", "танил сэдвийн гол санаа, практик нарийн ширийн зүйл"),
                4: ("longer texts where details change or are corrected", "дэлгэрэнгүй мэдээлэл өөрчлөгддөг урт бичвэр"),
                5: ("complex arguments and the writer's attitude", "нарийн төвөгтэй аргумент, зохиогчийн байр суурь"),
                6: ("abstract, nuanced texts and implied meaning", "хийсвэр, нарийн утгатай бичвэр")},
    "listening": {1: ("slow, simple personal information", "удаан, энгийн хувийн мэдээлэл"),
                  2: ("short everyday announcements and conversations", "өдөр тутмын богино мэдэгдэл, яриа"),
                  3: ("conversations where plans or details change", "төлөвлөгөө, мэдээлэл өөрчлөгддөг яриа"),
                  4: ("faster conversations with numbers, times and corrections", "тоо, цаг, засвартай хурдан яриа"),
                  5: ("extended talks with opinions and contrasts", "санал бодол, эсрэг тэмцэл бүхий урт яриа"),
                  6: ("subtle, idiomatic speech and implied meaning", "нарийн, хэллэгтэй яриа, далд утга")},
}
SKILL_MN = {"reading": "Унших", "listening": "Сонсох", "writing": "Бичих", "speaking": "Ярих"}


def _rl_feedback(skill: str, rows: list[dict], idx: int, border: bool, answered: int) -> list[dict]:
    out: list[dict] = []
    word = "text" if skill == "reading" else "recording"
    if answered == 0:
        return [{"en": f"No answers were given in the {skill} part, so no level can be shown.", "mn": f"{SKILL_MN[skill]} хэсэгт хариулаагүй тул түвшин гаргах боломжгүй."}]
    if idx == 0:
        out.append({"en": f"You did not yet answer both A1 questions correctly. Start with very short {word}s about personal information and read or listen slowly, more than once.",
                    "mn": f"Та A1 түвшний хоёр асуултад хоёуланд нь зөв хариулж чадсангүй. Хувийн мэдээлэлтэй маш богино {('бичвэр' if skill == 'reading' else 'бичлэг')}ээс эхэлж, удаан, олон давтан {('унш' if skill == 'reading' else 'сонс')}оорой."})
    else:
        en, mn = DESCR[skill][idx]
        out.append({"en": f"Strong: you handled {en} well (level {LEVEL_LABEL[idx]}).", "mn": f"Сайн: та {mn}-г сайн ойлгосон ({LEVEL_LABEL[idx]} түвшин)."})
    if idx < 6:
        nxt = DESCR[skill][idx + 1]
        tail = " You were close: one of the two questions at that level was right." if border else ""
        tail_mn = " Та ойрхон байсан: тухайн түвшний хоёр асуултын нэгийг зөв хариулсан." if border else ""
        out.append({"en": f"Next step ({LEVEL_LABEL[idx + 1]}): work on {nxt[0]}.{tail}", "mn": f"Дараагийн алхам ({LEVEL_LABEL[idx + 1]}): {nxt[1]} дээр ажиллана.{tail_mn}"})
    # the first three mistakes below the level cap are the most useful: they show what was misread
    shown = 0
    for r in rows:
        for d in r["questions"]:
            if not d["correct"] and shown < 3:
                shown += 1
                yours = d["yours"] if d["yours"] else "no answer"
                out.append({"en": f"At {r['level']}: “{d['prompt']}” — you chose “{yours}”; the correct answer is “{d['answer']}”. {d['why']}",
                            "mn": f"{r['level']} түвшин: “{d['prompt']}” — таны хариулт “{yours}”, зөв хариулт “{d['answer']}”. {d['why']}"})
    if idx >= 3 and any(not d["correct"] for r in rows[:idx] for d in r["questions"]):
        pass
    return out


def _writing_feedback(rub: dict, idx: int, n: int, min_words: int) -> list[dict]:
    c = rub["criteria"]
    out = []
    if n < 5:
        return [{"en": "No writing was submitted, so no level can be shown.", "mn": "Бичвэр оруулаагүй тул түвшин гаргах боломжгүй."}]
    if c["task"] >= 80:
        out.append({"en": f"Strong: you completed the task and wrote enough ({n} words).", "mn": f"Сайн: даалгаврыг гүйцэтгэж, хангалттай урт ({n} үг) бичсэн."})
    else:
        out.append({"en": f"Task completion was weak: you wrote {n} words and about {min_words} were needed, so some parts of the task were left undeveloped.",
                    "mn": f"Даалгаврын гүйцэтгэл сул: {n} үг бичсэн ч ойролцоогоор {min_words} үг хэрэгтэй байсан тул зарим хэсэг дутуу дэлгэрсэн."})
    if c["cohesion"] < 45:
        out.append({"en": "Coherence and cohesion were weak: the ideas were not clearly connected. Link sentences with words such as because, so, however and for example, and make sure each sentence follows from the one before it.",
                    "mn": "Өгүүлбэрийн уялдаа холбоо (coherence, cohesion) сул байсан: санаанууд хоорондоо тодорхой холбогдоогүй. because, so, however, for example зэрэг холбоос үг ашиглаж, өгүүлбэр бүр өмнөхөөсөө логикоор үргэлжилдэг байлгаарай."})
    else:
        out.append({"en": "Good: you connected your ideas with linking words, which makes the text easier to follow.", "mn": "Сайн: холбоос үг ашиглан санаагаа холбосон тул бичвэр ойлгомжтой болсон."})
    if c["grammar"] < 55:
        out.append({"en": "Sentence control needs work: some sentences are too short or unfinished, or lack capital letters and full stops, and a few are hard to understand. Re-read each sentence and check that it expresses one clear idea.",
                    "mn": "Өгүүлбэрийн бүтцэд анхаарах хэрэгтэй: зарим өгүүлбэр хэт богино эсвэл дутуу, том үсэг, цэггүй, зарим нь утга санаа ойлгомжгүй. Өгүүлбэр бүрийг дахин уншиж, нэг тодорхой санаа илэрхийлж байгаа эсэхийг шалгаарай."})
    else:
        out.append({"en": "Good: your sentences were mostly well formed, with capital letters and full stops.", "mn": "Сайн: өгүүлбэрүүд ихэвчлэн зөв бүтэцтэй, том үсэг, цэгтэй байсан."})
    if c["vocabulary"] < 50:
        out.append({"en": "Your vocabulary range was limited and words were repeated. Replace common words (good, nice, very) with more specific ones.",
                    "mn": "Үгийн сан хязгаарлагдмал, үг давтагдсан байна. good, nice, very зэрэг энгийн үгсийг илүү тодорхой үгээр солиорой."})
    flags = rub.get("flags") or []
    if "off_topic" in flags:
        out.append({"en": "Parts of the answer did not address the question. Read the task again and answer exactly what is asked.", "mn": "Хариултын зарим хэсэг асуултад хариулаагүй байна. Даалгаврыг дахин уншиж, асуусан зүйлд яг хариулаарай."})
    if "repetitive" in flags:
        out.append({"en": "The same phrases or sentences were repeated, which lowered the score.", "mn": "Ижил хэллэг, өгүүлбэр давтагдсан нь оноог бууруулсан."})
    return out


def _speaking_feedback(ev: dict) -> list[dict]:
    n = ev["word_count"]
    if n < 8:
        return [{"en": "Almost nothing was said or recorded, so no level can be shown. Allow the microphone, or type your answers.", "mn": "Бараг юу ч хэлээгүй эсвэл бичлэг орсонгүй тул түвшин гаргах боломжгүй. Микрофоныг зөвшөөрөх эсвэл хариултаа бичнэ үү."}]
    out = []
    if ev["elaboration"] < 60:
        out.append({"en": f"Weak: you did not develop your answers (about {n} words in total). When you introduce yourself or talk about everyday things, say 4–5 sentences: give a detail, a reason and an example for each point.",
                    "mn": f"Сул: хариултаа дэлгэрүүлж чадаагүй (нийт ойролцоогоор {n} үг). Өөрийгөө танилцуулах, энгийн сэдвээр ярихдаа 4–5 өгүүлбэр хэлж, санаа бүрт нэмэлт мэдээлэл, шалтгаан, жишээ оруулаарай."})
    else:
        out.append({"en": "Strong: you gave full answers with enough detail.", "mn": "Сайн: хангалттай дэлгэрэнгүй, бүрэн хариулсан."})
    if ev["connectives"] < 40:
        out.append({"en": "Link your ideas with words such as and, but, because, so and however, so that your speech sounds connected.", "mn": "Ярианы уялдааг сайжруулахын тулд and, but, because, so, however зэрэг холбоос үг ашиглаарай."})
    if ev["variety"] < 45:
        out.append({"en": "Your vocabulary was repetitive. Try to use different words for the same idea.", "mn": "Үгийн сан давтагдсан байна. Нэг санааг өөр өөр үгээр илэрхийлэхийг хичээгээрэй."})
    if ev["complexity"] < 40:
        out.append({"en": "Try longer sentences with because, when, who or which instead of only short sentences.", "mn": "Зөвхөн богино өгүүлбэр биш, because, when, who, which ашигласан урт өгүүлбэр хэлж үзээрэй."})
    return out


def _recommend(skills: dict, overall_idx: int) -> list[dict]:
    weakest = min(skills, key=lambda s: skills[s]["index"])
    strongest = max(skills, key=lambda s: skills[s]["index"])
    start = max(1, overall_idx)
    lv = LEVEL_LABEL[overall_idx] if overall_idx else "A0"
    out = [{"en": f"Your strongest skill is {strongest}, and the one that needs most work is {weakest}. Give {weakest} some extra time every day.",
            "mn": f"Таны хамгийн сайн чадвар: {SKILL_MN[strongest]}, хамгийн их ажиллах шаардлагатай чадвар: {SKILL_MN[weakest]}. {SKILL_MN[weakest]} дээр өдөр бүр нэмэлт цаг гаргаарай."},
           {"en": f"Start with the {lv if overall_idx else 'A0'} General English course. When you feel confident, take the level-up exam to move on.",
            "mn": f"{lv if overall_idx else 'A0'} ерөнхий англи хэлний сургалтаас эхлээрэй. Өөртөө итгэлтэй болсон үедээ түвшин ахих шалгалт өгч дараагийн түвшинд шилжинэ үү."}]
    if skills["speaking"]["index"] < start or skills["writing"]["index"] < start:
        out.append({"en": "Practise short speaking and writing tasks every day: they are the skills that improve fastest with regular output.",
                    "mn": "Ярих, бичих богино даалгаврыг өдөр бүр хийгээрэй: тогтмол давтвал эдгээр чадвар хамгийн хурдан сайжирдаг."})
    return out


def submit(db: Session, user: User, attempt_id: uuid.UUID, answers: dict) -> LevelTestAttempt:
    a = get_attempt(db, user, attempt_id)
    if a.status != "in_progress":
        raise AppError("attempt_closed", "This attempt has already been submitted", 409, "Энэ оролдлого аль хэдийн илгээгдсэн")
    v = a.variant
    reading = _grade_mcq(D.READING[v], answers.get("reading") or {}, "r")
    listening = _grade_mcq(D.LISTENING[v], answers.get("listening") or {}, "l")
    r_idx, r_b = _level_from_passes(reading)
    l_idx, l_b = _level_from_passes(listening)
    r_ans = sum(1 for r in reading for d in r["questions"] if d["yours"])
    l_ans = sum(1 for r in listening for d in r["questions"] if d["yours"])
    w_text = str(answers.get("writing") or "")[:6000]
    w_idx, w_rub = _writing_index(w_text, D.WRITING[v]["min_words"], D.WRITING[v]["prompt"])
    s_texts = [str(x)[:4000] for x in (answers.get("speaking") or [])][:3]
    s_idx, s_ev = _speaking_eval(s_texts)
    skills = {
        "reading": {"index": r_idx, "level": LEVEL_LABEL[r_idx], "borderline": r_b, "levels": [{"level": r["level"], "correct": r["correct"]} for r in reading]},
        "listening": {"index": l_idx, "level": LEVEL_LABEL[l_idx], "borderline": l_b, "levels": [{"level": r["level"], "correct": r["correct"]} for r in listening]},
        "writing": {"index": w_idx, "level": LEVEL_LABEL[w_idx], "words": w_rub["word_count"], "criteria": w_rub["criteria"]},
        "speaking": {"index": s_idx, "level": LEVEL_LABEL[s_idx], "details": s_ev},
    }
    overall_idx = int(sum(s["index"] for s in skills.values()) / 4 + 0.5)
    feedback = {
        "reading": _rl_feedback("reading", reading, r_idx, r_b, r_ans), "listening": _rl_feedback("listening", listening, l_idx, l_b, l_ans),
        "writing": _writing_feedback(w_rub, w_idx, w_rub["word_count"], D.WRITING[v]["min_words"]), "speaking": _speaking_feedback(s_ev),
    }
    english_only = overall_idx >= 4  # B2 and above: English only
    result = {"overall": LEVEL_LABEL[overall_idx], "overall_index": overall_idx, "skills": skills, "feedback": feedback,
              "summary": _recommend(skills, overall_idx), "english_only": english_only,
              "disclaimer_en": DISCLAIMER_EN, "disclaimer_mn": DISCLAIMER_MN, "method": "automatic_estimate"}
    a.result, a.answers, a.status, a.submitted_at = result, {"writing": w_text, "speaking": s_texts}, "submitted", utcnow()
    p = get_or_create_profile(db, user)
    if p.placement_required or p.current_level is None:
        p.current_level = CEFRLevel(LEVEL_LABEL[overall_idx] if overall_idx else "A0")
        p.placement_required = False
        p.placement_completed_at = utcnow()
    db.commit()
    db.refresh(a)
    return a


def result_payload(a: LevelTestAttempt, detailed: bool = True) -> dict:
    """Everyone sees the overall level. The skill levels and the written feedback are for members (detailed=True)."""
    r = a.result
    if detailed:
        return {"id": a.id, "submitted_at": a.submitted_at, "locked": False, **r}
    keep = ("overall", "overall_index", "english_only", "disclaimer_en", "disclaimer_mn", "method")
    return {"id": a.id, "submitted_at": a.submitted_at, "locked": True, **{k: r[k] for k in keep if k in r}}


# ---------- audio ----------
def level_scripts() -> list[tuple[str, str]]:
    return [(_audio_key(sc), sc) for v in D.LISTENING for _lv, sc, _q in v]


def level_audio_status(db: Session) -> dict:
    items = level_scripts()
    have = _has_clip(db, [k for k, _ in items])
    return {"total": len(items), "ready": sum(1 for k, _ in items if k in have), "none": sum(1 for k, _ in items if k not in have),
            "error": tts._errors.get("leveltest")}
