"""Notes on a student's own writing or spoken answer (no AI call).

The automatic rubric gives numbers. These notes point at the student's own words: what to change, where it is, and what already works.
Every check is narrow on purpose. A note the student can't trust is worse than no note, so anything that needs judgement is left to the
AI or a teacher. Each note is {"kind", "tone": "fix" | "good" | "tip", "quote", "better", "count", "again", "en", "mn"}."""
import re

from app.services.answer_diagnosis import IRREGULAR_PAST
from app.services.writing_rubric import LINKERS, _keywords, _sentences, _stem

MAX_FIXES = 4
_SUBJECT = r"(?:I|you|he|she|it|we|they|people|students|children)"
# Words before "he have", "she don't" that make the plain verb right: "does he have", "let it have", "you and she have".
_PLAIN_AFTER = {"does", "did", "do", "will", "would", "can", "could", "should", "may", "might", "must", "shall", "let", "make", "makes",
                "made", "help", "helps", "or", "than", "see", "saw", "have", "having", "of", "to", "both"}
_SUBJUNCTIVE = re.compile(r"\b(?:suggest|recommend|insist|demand|require|request|propose|ask|essential|important|vital|necessary|crucial|if)", re.I)  # "I suggest that he have a rest"
_CLAUSE_START = {"because", "but", "so", "when", "that", "think", "if", "although", "while"}
_COMPARATIVES = "better|worse|easier|harder|cheaper|bigger|smaller|faster|slower|stronger|healthier|happier|older|younger|taller|safer|cleaner"
_UNCOUNTABLE = {"informations": "information", "advices": "advice", "furnitures": "furniture", "homeworks": "homework",
                "equipments": "equipment", "knowledges": "knowledge", "luggages": "luggage", "softwares": "software"}
_ED_BASE = re.compile(r"(?:eed|^(?:shed|wed|embed|shred|spread|bed))$")
_OVERUSED = {"good": "useful, enjoyable, effective", "bad": "harmful, difficult, unpleasant", "big": "large, serious, major",
             "important": "essential, necessary, valuable", "nice": "friendly, pleasant, comfortable", "very": "really, extremely, or a stronger word (very big: huge)",
             "thing": "say what it is: a problem, a habit, an idea", "things": "say what they are: problems, habits, ideas",
             "many": "a lot of, several, a large number of", "think": "believe, feel, in my view"}
_NOT_IN_SPEECH = {"small_i", "capital", "full_stop"}  # a transcript has no real capitals or full stops


def _clip(sentence: str, start: int, end: int, room: int = 34) -> str:
    """The words around a mistake, cut at word borders."""
    a, b = max(0, start - room), min(len(sentence), end + room)
    while a > 0 and not sentence[a - 1].isspace():
        a -= 1
    while b < len(sentence) and not sentence[b].isspace():
        b += 1
    return ("… " if a else "") + " ".join(sentence[a:b].split()) + (" …" if b < len(sentence) else "")


def _match_case(like: str, word: str) -> str:
    return word[:1].upper() + word[1:] if like[:1].isupper() else word


def _checks(sentence: str):
    """Yield (kind, start, end, better, English, Mongolian) for one sentence."""
    for m in re.finditer(r"(?<![\w'.])i(?![\w.])", sentence):
        if not re.match(r"\)", sentence[m.end():]):  # not the i) of a list
            yield "small_i", *m.span(), "I", "“I” is always a capital letter, also in the middle of a sentence.", "«I» өгүүлбэрийн дунд ч үргэлж том үсгээр бичигдэнэ."
    for m in re.finditer(r"\b(he|she|it) (don't|have)\b", sentence, re.I):
        before = re.findall(r"[A-Za-z']+", sentence[:m.start()].lower())[-1:]
        if before and (before[0] in _PLAIN_AFTER or _SUBJUNCTIVE.search(sentence[:m.start()])):
            continue
        if before == ["and"] and not re.search(r"\b(?:is|are|was|were|has|have|had|do|does|did|don't|can|will|likes?|lives?|works?|wants?|went|goes|'s)\b(?!.*\b(?:he|she|I|you|it) and\s*$)", sentence[:m.start()], re.I):
            continue  # "my brother and she have": two people
        if m[1].lower() == "it" and before and before[0] not in _CLAUSE_START and not re.search(r"[,;:]\s*$", sentence[:m.start()]):
            continue  # "attempts to repeat it have failed"
        right = "doesn't" if m[2].lower() == "don't" else "has"
        yield ("he_verb", *m.span(), f"{m[1]} {right}", f"After he, she and it, use “{right}”.", f"He, she, it-ийн ард «{right}» хэрэглэнэ.")
    for m in re.finditer(r"\b(didn't|did not|doesn't|does not|don't|do not) (\w+)\b", sentence, re.I):
        word = m[2].lower()
        base = IRREGULAR_PAST.get(word)
        if base:
            better = f"{m[1]} {base}"
        elif word.endswith("ed") and len(word) > 4 and not _ED_BASE.search(word):
            better = None
        else:
            continue
        yield ("after_did", *m.span(), better, f"“{m[1]}” already carries the time, so the next verb stays in its basic form.",
               f"«{m[1]}» цагийг аль хэдийн заасан тул дараагийн үйл үг үндсэн хэлбэрээрээ үлдэнэ.")
    for m in re.finditer(r"\b(a) ([aeiou][a-z]+)\b", sentence, re.I):
        word = m[2].lower()
        if m[1] == "A" and m.start() > 0:  # "vitamin A is", "plan A or B"
            continue
        if re.match(r"(?:eu|ew|one|once|uni(?!n|m)|us[aeiu]|ut[ei]|ubiq|uk|ur[aio])", word) or word in ("and", "or", "is", "in", "as", "if", "at", "on"):
            continue
        yield "a_an", *m.span(), f"{_match_case(m[1], 'an')} {m[2]}", f"“{m[2]}” starts with a vowel sound, so it takes “an”.", f"«{m[2]}» эгшиг авиагаар эхэлдэг тул «an» авна."
    for m in re.finditer(rf"\b({_SUBJECT}) (can|should|could|must|might) to (?=[a-z])", sentence, re.I):
        yield "modal_to", m.start(), m.end() - 1, f"{m[1]} {m[2]}", f"After “{m[2]}” there is no “to”.", f"«{m[2]}»-ийн ард «to» орохгүй."
    for m in re.finditer(r"\b(I am|I'm|you are|we are|they are|he is|she is) (agree|disagree)\b", sentence, re.I):
        subject = re.split(r"[ ']", m[1])[0]
        verb = m[2] + ("s" if subject.lower() in ("he", "she") else "")
        yield "be_agree", *m.span(), f"{subject} {verb}", f"“{m[2].capitalize()}” is a verb in English, so it doesn't need am, is or are.", f"«{m[2].capitalize()}» англиар үйл үг тул am, is, are хэрэггүй."
    for m in re.finditer(rf"\bmore ({_COMPARATIVES})\b", sentence, re.I):
        before = re.findall(r"[a-z']+", sentence[:m.start()].lower())[-1:]
        after = re.match(r" [a-z]+", sentence[m.end():])
        if before and before[0] in ("many", "some", "no", "any", "few", "two", "three") or (after and after[0].strip() not in ("than", "and", "for", "in", "if", "when", "because", "but")):
            continue  # "some more older people" can be right
        yield "double_more", *m.span(), m[1], f"“{m[1]}” already means more, so leave out “more”.", f"«{m[1]}» өөрөө «илүү» гэсэн утгатай тул «more» хэрэггүй."
    for m in re.finditer(r"\b(" + "|".join(_UNCOUNTABLE) + r")\b", sentence, re.I):
        right = _match_case(m[1], _UNCOUNTABLE[m[1].lower()])
        yield "uncountable", *m.span(), right, f"“{right}” has no plural in English.", f"«{right}» англи хэлэнд олон тоогүй."
    for m in re.finditer(r"\bthere(?: is|'s) (many|several|a lot of (?:people|children|students|things|problems|ways|reasons|places|cars|books))\b", sentence, re.I):
        yield "there_are", *m.span(), f"{_match_case(sentence[m.start()], 'there')} are {m[1]}", "More than one: use “there are”.", "Нэгээс олон байвал «there are» хэрэглэнэ."
    m = re.match(r"\s*(?:(?:many|some|most|young|old) )?people (is|was|has)\b", sentence, re.I)
    if m:
        right = {"is": "are", "was": "were", "has": "have"}[m[1].lower()]
        yield ("people_are", *m.span(), sentence[:m.start(1)].strip() + f" {right}", f"“People” is plural, so use “{right}”.", f"«People» олон тоо тул «{right}» хэрэглэнэ.")
    for m in re.finditer(r"\b(discuss(?:es|ed|ing)?) about\b", sentence, re.I):
        yield "discuss_about", *m.span(), m[1], f"Leave out “about” after “{m[1]}”: discuss a problem.", f"«{m[1]}»-ийн ард «about» орохгүй: discuss a problem."
    for m in re.finditer(r"\b(depend(?:s|ed)?|depending) (of|from)\b", sentence, re.I):
        yield "depend_on", *m.span(), f"{m[1]} on", f"The word after “{m[1]}” is “on”.", f"«{m[1]}»-ийн ард «on» орно."
    m = re.match(r"\s*(although|though|even though)\b[^,;]*, but\b", sentence, re.I)
    if m:
        start = m[0].rindex("but")
        yield ("although_but", start, m.end(), None, f"“{m[1].capitalize()}” and “but” do the same job. Keep one and take out the other.",
               f"«{m[1].capitalize()}», «but» хоёр ижил үүрэгтэй. Нэгийг нь үлдээгээд нөгөөг нь хас.")
    m = re.match(r"\s*because\b(?! of)[^,;]*, so\b", sentence, re.I)
    if m:
        start = m[0].rindex("so")
        yield ("because_so", start, m.end(), None, "“Because” and “so” do the same job. Keep one and take out the other.",
               "«Because», «so» хоёр ижил үүрэгтэй. Нэгийг нь үлдээгээд нөгөөг нь хас.")


def _fixes(sentences: list[str], speaking: bool) -> list[dict]:
    found: dict[str, dict] = {}

    def add(kind, quote, better, en, mn):
        if speaking and kind in _NOT_IN_SPEECH:
            return
        if kind in found:
            found[kind]["count"] += 1
        else:
            found[kind] = {"kind": kind, "tone": "fix", "quote": quote, "better": better, "count": 1, "en": en, "mn": mn}
    previous = "."
    for s in sentences:
        new_start = re.search(r"[.!?][\"'”’)\]]*$", previous) and not re.search(r"\b(?:[ap]\.m|e\.g|i\.e|etc|Mr|Mrs|Ms|Dr|vs)\.$", previous)
        previous = s.strip()
        for kind, a, b, better, en, mn in _checks(s):
            add(kind, _clip(s, a, b), better, en, mn)
        first = re.match(r"[\"'“‘\s]*([A-Za-z])", s)
        if new_start and first and first[1].islower() and not re.match(r"[\"'“‘(\s]*i\b", s):
            add("capital", _clip(s, 0, 1), None, "Start each sentence with a capital letter.", "Өгүүлбэр бүрийг том үсгээр эхлүүлнэ.")
    if sentences and len(sentences[-1].split()) > 4 and not re.search(r"[.!?…][\"'”’)\]]*$", sentences[-1].strip()):
        s = sentences[-1].strip()
        add("full_stop", _clip(s, len(s) - 1, len(s)), None, "Finish your last sentence with a full stop.", "Сүүлчийн өгүүлбэрээ цэгээр төгсгөнө.")
    return sorted(found.values(), key=lambda n: -n["count"])


def _good(text: str, prompt: str | None) -> dict | None:
    """One thing that works, with the student's own sentence as proof."""
    clean = [s for s in _sentences(text) if next(_checks(s), None) is None]  # never praise a sentence that is about to be corrected
    for level in ("advanced", "intermediate"):
        for s in clean:
            for l in sorted(LINKERS[level], key=len, reverse=True):
                m = re.search(rf"\b{re.escape(l)}\b", s, re.I)
                if m and l != "since" and l not in (prompt or "").lower() and len(s.split()) >= 6:
                    return {"kind": "linker", "tone": "good", "quote": _clip(s, *m.span(), room=90), "better": None, "count": 1,
                            "en": f"“{l.capitalize()}” helps your reader see how two ideas connect.",
                            "mn": f"«{l.capitalize()}» хоёр санаа хэрхэн холбогдож байгааг уншигчид харуулж байна."}
    return None


def _tips(text: str, words: list[str], prompt: str | None, min_words: int | None, speaking: bool, duration: int | None) -> list[dict]:
    out = []
    n = len(words)

    def tip(kind, en, mn, quote=None):
        out.append({"kind": kind, "tone": "tip", "quote": quote, "better": None, "count": 1, "en": en, "mn": mn})
    if min_words and n < min_words:
        short = min_words - n
        if speaking:
            tip("length", f"You said {n} words and the task needs about {min_words}. Add one reason and one real example.",
                f"Та {n} үг хэлсэн, даалгаварт {min_words} орчим үг хэрэгтэй. Нэг шалтгаан, нэг бодит жишээ нэмээрэй.")
        else:
            tip("length", f"You wrote {n} of {min_words} words, so {short} more {'is' if short == 1 else 'are'} needed. Choose your shortest idea and add an example to it.",
                f"Та {min_words} үгээс {n} үг бичсэн, {short} үг дутуу. Хамгийн богино санаагаа сонгоод жишээ нэмээрэй.")
    topic = _keywords(prompt or "")
    counts = {w: words.count(w) for w in _OVERUSED if words.count(w) >= (5 if n >= 80 else 4) and words.count(w) / n >= 0.02 and _stem(w) not in topic}
    if counts:
        w = max(counts, key=counts.get)
        tip("overused", f"You used “{w}” {counts[w]} times. Try: {_OVERUSED[w]}.", f"Та «{w}» гэж {counts[w]} удаа хэрэглэсэн. Оронд нь: {_OVERUSED[w]}.")
    if not speaking:
        longest = max(_sentences(text), key=lambda s: len(s.split()), default="")
        if len(longest.split()) > 40:
            tip("long_sentence", f"This sentence has {len(longest.split())} words. Find the place where a new idea starts and put a full stop there.",
                f"Энэ өгүүлбэр {len(longest.split())} үгтэй. Шинэ санаа эхэлж байгаа газрыг олоод цэг тавиарай.", _clip(longest, 0, 40))
    text_l = f" {' '.join(words)} "
    used = {l for level in LINKERS.values() for l in level if f" {l} " in text_l}
    if n >= 30 and not used - {"and", "also", "then"} and not set(words) & {"when", "if", "who", "which", "where"}:
        tip("linkers", "Your ideas stand side by side. Join two of them with because, but or so.", "Санаанууд чинь тус тусдаа байна. Хоёрыг нь because, but эсвэл so-оор холбоорой.")
    if speaking:
        fillers = [w for w in words if w in ("um", "uh", "er", "erm", "hmm")]
        if len(fillers) >= 4 and len(fillers) / n > 0.05:
            tip("fillers", f"“Um” and “er” came up {len(fillers)} times. A short silence is fine while you think.",
                f"«Um», «er» {len(fillers)} удаа гарсан. Бодож байхдаа түр чимээгүй байсан ч зүгээр.")
        if duration and duration >= 15 and n * 60 / duration < 70:
            tip("pace", f"You said {n} words in {duration} seconds. Say the same answer once more, without looking, and try to use fewer pauses.",
                f"Та {duration} секундэд {n} үг хэлсэн. Яг энэ хариултаа харахгүйгээр дахин хэлж, завсарлагаа багасгаж үзээрэй.")
    return out


def notes(text: str | None, *, prompt: str | None = None, min_words: int | None = None, speaking: bool = False,
          duration: int | None = None, earlier: list[dict] | None = None) -> list[dict]:
    """The notes for one text. `earlier` is the notes of the student's previous text: a mistake that comes back is marked "again"."""
    text = (text or "").strip()
    words = [w.lower() for w in re.findall(r"[A-Za-z']+", text)]
    if len(words) < 5:
        return []
    before = {n["kind"] for n in earlier or [] if n.get("tone") == "fix"}
    sentences = [s for part in text.splitlines() for s in _sentences(part)]
    fixes = _fixes(sentences, speaking)
    for f in fixes:
        f["again"] = f["kind"] in before
    fixes.sort(key=lambda f: (not f["again"], -f["count"]))
    good = _good(text, prompt)
    return ([good] if good else []) + fixes[:MAX_FIXES] + _tips(text, words, prompt, min_words, speaking, duration)[:3]
