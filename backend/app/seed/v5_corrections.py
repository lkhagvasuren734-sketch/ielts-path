"""V5 text corrections: grammar, Mongolian translations and answer mistakes found in the lesson content.

The list lives in v5_corrections.json. Every entry names the unit it belongs to and the exact old wording, so an entry
only changes the text that was reviewed. There are three kinds:

question  one question, found by unit + prompt + its reviewed options or accepted answers
gloss     a vocabulary word whose Mongolian meaning was wrong, corrected in every place that repeats it
text      an exact piece of wording, corrected in the lesson text of the listed units

Recorded material is never written: audio transcripts, voices, audio links, blocks that carry a transcript or media, and
IELTS tests are all skipped. IDs, question order, points and multiple-choice answer keys stay as they are. An entry whose
old wording is not in the database is reported instead of guessed at, and running the list twice changes nothing.
"""
import copy
import json
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

BLOCK_FIELDS = ("heading", "body_en", "body_mn", "data")
EXERCISE_FIELDS = ("title", "title_mn", "instructions_en", "instructions_mn", "passage")
QUESTION_FIELDS = ("prompt", "prompt_mn", "options", "explanation_en", "explanation_mn")
TITLE_FIELDS = ("title", "title_mn", "description", "description_mn", "summary", "summary_mn")
VOCAB_FIELDS = ("definition_en", "definition_mn", "example_sentence", "example_mn")


def corrections() -> list[dict]:
    return json.loads(Path(__file__).with_name("v5_corrections.json").read_text(encoding="utf-8"))


@dataclass
class Report:
    changed: int = 0
    already: int = 0
    unmatched: list[str] = field(default_factory=list)


def label(entry: dict) -> str:
    return f"{entry['kind']} {entry.get('unit') or ','.join(entry.get('units', []))}: " + (
        entry.get("prompt") or entry.get("word") or entry["find"])[:80]


def replace_text(value, old: str, new: str):
    """Replace old with new in every string of a text or JSON value."""
    if isinstance(value, str):
        return value.replace(old, new)
    if isinstance(value, list):
        return [replace_text(v, old, new) for v in value]
    if isinstance(value, dict):
        return {k: replace_text(v, old, new) for k, v in value.items()}
    return value


def contains(value, needle: str) -> bool:
    if isinstance(value, str):
        return needle in value
    if isinstance(value, list):
        return any(contains(v, needle) for v in value)
    if isinstance(value, dict):
        return any(contains(v, needle) for v in value.values())
    return False


def _set(row, name: str, value) -> bool:
    if getattr(row, name) == value:
        return False
    setattr(row, name, value)
    return True


def _question_state(q, entry: dict) -> str | None:
    """'old' or 'new' when the question is exactly the reviewed one, before or after its correction."""
    answer = q.correct_answer or {}
    texts = [o["text"] for o in (q.options or [])]
    pairs = entry.get("options")
    for state in ("old", "new"):
        if q.prompt != (entry["prompt"] if state == "old" else entry.get("new_prompt", entry["prompt"])):
            continue
        if "accepted" in entry and answer.get("accepted") != entry["accepted"][state]:
            continue
        if pairs and sorted(texts) != sorted(o if state == "old" else n for o, n in pairs):
            continue
        if any(getattr(q, f) != entry[f][state] for f in ("prompt_mn", "explanation_en", "explanation_mn") if f in entry):
            continue
        return state
    return None


def correct_question(q, entry: dict) -> str | None:
    state = _question_state(q, entry)
    if state != "old":
        return state
    if "options" in entry:
        # The key of every option stays; only the wording shown next to it changes.
        wording = dict(entry["options"])
        q.options = [{**o, "text": wording[o["text"]]} for o in q.options]
    if "accepted" in entry:
        q.correct_answer = {**q.correct_answer, "accepted": list(entry["accepted"]["new"])}
    q.prompt = entry.get("new_prompt", q.prompt)
    for name in ("prompt_mn", "explanation_en", "explanation_mn"):
        if name in entry:
            setattr(q, name, entry[name]["new"])
    return "old"


def answer_text(q) -> str:
    answer = q.correct_answer or {}
    if answer.get("accepted"):
        return answer["accepted"][0]
    return next((o["text"] for o in (q.options or []) if o["key"] == answer.get("key")), "")


def correct_gloss_block(block, entry: dict) -> bool:
    """A word list keeps items such as {"en": "jam /…/ — …", "mn": "…"}."""
    data = copy.deepcopy(block.data)
    items = data.get("items") if isinstance(data, dict) else None
    for item in items if isinstance(items, list) else []:
        if isinstance(item, dict) and item.get("mn") == entry["old"] and str(item.get("en", "")).startswith(entry["word"] + " "):
            item["mn"] = entry["new"]
    return _set(block, "data", data)


def correct_gloss_question(q, entry: dict) -> bool:
    word = entry["word"]
    about = answer_text(q) == word or f"“{word}”" in (q.prompt or "") or re.match(re.escape(word) + r"(:| —)", q.explanation_en or "")
    if not about:
        return False
    changed = False
    if q.explanation_mn == entry["old"]:
        changed |= _set(q, "explanation_mn", entry["new"])
    for name in ("prompt", "explanation_en"):
        value = getattr(q, name)
        if value:
            changed |= _set(q, name, value.replace(f"({entry['old']})", f"({entry['new']})"))
    return changed


def apply_corrections(db, entries: list[dict] | None = None) -> Report:
    from sqlalchemy import select

    from app.models import Exercise, Lesson, LessonContent, Module, Question, Vocabulary

    entries = corrections() if entries is None else entries
    units = sorted({u for e in entries for u in (e.get("units") or [e["unit"]])})
    rows: dict[str, list] = defaultdict(list)  # unit -> [(row, fields)]
    blocks, questions = defaultdict(list), defaultdict(list)
    for unit, module in db.execute(select(Module.slug, Module).where(Module.slug.in_(units))):
        rows[unit].append((module, [f for f in TITLE_FIELDS if hasattr(module, f)]))
    for unit, lesson in db.execute(select(Module.slug, Lesson).join(Lesson, Lesson.module_id == Module.id).where(Module.slug.in_(units))):
        rows[unit].append((lesson, [f for f in TITLE_FIELDS if hasattr(lesson, f)]))
    for unit, block in db.execute(select(Module.slug, LessonContent).join(Lesson, LessonContent.lesson_id == Lesson.id)
                                  .join(Module, Lesson.module_id == Module.id).where(Module.slug.in_(units))):
        if block.transcript is None and block.media_url is None:
            rows[unit].append((block, BLOCK_FIELDS))
            blocks[unit].append(block)
    exercises = [(unit, ex) for unit, ex in db.execute(
        select(Module.slug, Exercise).join(Lesson, Exercise.lesson_id == Lesson.id).join(Module, Lesson.module_id == Module.id)
        .where(Module.slug.in_(units)))]
    by_exercise = defaultdict(list)
    for q in db.scalars(select(Question).where(Question.exercise_id.in_([ex.id for _, ex in exercises]))):
        by_exercise[q.exercise_id].append(q)
    for unit, ex in exercises:
        silent = ex.audio_transcript is None and ex.audio_url is None
        fields = [f for f in EXERCISE_FIELDS if hasattr(ex, f) and (silent or f != "passage")]
        rows[unit].append((ex, fields))
        for q in by_exercise[ex.id]:
            rows[unit].append((q, QUESTION_FIELDS))
            questions[unit].append((q, ex))
    vocabulary = list(db.scalars(select(Vocabulary)))

    report = Report()
    for entry in entries:
        changed, seen = 0, 0
        if entry["kind"] == "question":
            for q, _ in questions[entry["unit"]]:
                state = correct_question(q, entry)
                changed += state == "old"
                seen += state == "new"
        elif entry["kind"] == "gloss":
            for v in vocabulary:
                if v.word == entry["word"] and v.cefr_level.value == entry["level"]:
                    seen += v.definition_mn == entry["new"]
                    if v.definition_mn == entry["old"]:
                        changed += _set(v, "definition_mn", entry["new"])
            changed += sum(correct_gloss_block(b, entry) for b in blocks[entry["unit"]] if b.data)
            changed += sum(correct_gloss_question(q, entry) for q, _ in questions[entry["unit"]])
        else:
            if "within" in entry:  # only the reading text that contains this marker, and its own questions
                targets = [(ex, EXERCISE_FIELDS) for u in entry["units"] for x, ex in exercises
                           if x == u and ex.audio_transcript is None and ex.audio_url is None and entry["within"] in (ex.passage or "")]
                targets += [(q, QUESTION_FIELDS) for ex, _ in list(targets) for q in by_exercise[ex.id]]
            else:
                targets = [t for u in entry["units"] for t in rows[u]]
                targets += [(v, VOCAB_FIELDS) for v in vocabulary] if entry.get("vocabulary") else []
            for row, fields in targets:
                for name in fields:
                    value = getattr(row, name, None)
                    if contains(value, entry["find"]):
                        changed += _set(row, name, replace_text(value, entry["find"], entry["replace"]))
                    elif contains(value, entry["replace"]):
                        seen += 1
        report.changed += changed
        report.already += not changed and bool(seen)
        if not changed and not seen:
            report.unmatched.append(label(entry))
    return report
