"""What exactly is different between a student's answer and the right one (no AI call).

`diagnose` compares a wrong answer with the closest accepted answer and names one cause: a missing word, a wrong ending, the word
order, one wrong letter and so on. It only says what can be read off the two texts. When nothing certain can be said it returns None
and the student sees the question's own explanation.

`focus` looks at all the wrong answers of one exercise or test and, when several have the same cause, says so and says what to check
next time."""
import re
import unicodedata
from collections import Counter
from difflib import SequenceMatcher

from app.services.grading import normalize

ARTICLES = {"a", "an", "the"}
BE = {"am", "is", "are", "was", "were", "be", "been", "being"}
AUX = {"do", "does", "did", "have", "has", "had", "will", "would"}
PREPOSITIONS = {"in", "on", "at", "to", "for", "of", "from", "with", "by", "about", "into", "since", "during", "until", "over", "under",
                "between", "among", "against", "through"}
# base: past, past participle. Only verbs whose forms are not made with -ed.
_IRREGULAR = """be:was/were:been begin:began:begun break:broke:broken bring:brought:brought build:built:built buy:bought:bought
catch:caught:caught choose:chose:chosen come:came:come do:did:done draw:drew:drawn drink:drank:drunk drive:drove:driven eat:ate:eaten
fall:fell:fallen feel:felt:felt fight:fought:fought find:found:found fly:flew:flown forget:forgot:forgotten get:got:got give:gave:given
go:went:gone grow:grew:grown have:had:had hear:heard:heard hold:held:held keep:kept:kept know:knew:known lead:led:led leave:left:left
lend:lent:lent lose:lost:lost make:made:made mean:meant:meant meet:met:met pay:paid:paid ride:rode:ridden ring:rang:rung rise:rose:risen
run:ran:run say:said:said see:saw:seen sell:sold:sold send:sent:sent shake:shook:shaken sing:sang:sung sit:sat:sat sleep:slept:slept
speak:spoke:spoken spend:spent:spent stand:stood:stood steal:stole:stolen swim:swam:swum take:took:taken teach:taught:taught
tell:told:told think:thought:thought throw:threw:thrown understand:understood:understood wake:woke:woken wear:wore:worn win:won:won
write:wrote:written"""
IRREGULAR_BASE: dict[str, str] = {}   # any irregular form -> base
IRREGULAR_PAST: dict[str, str] = {}   # past simple only -> base
for _entry in _IRREGULAR.split():
    _base, _past, _pp = _entry.split(":")
    for _f in (_base, *_past.split("/"), _pp):
        IRREGULAR_BASE[_f] = _base
    for _f in _past.split("/"):
        if _f != _base:
            IRREGULAR_PAST[_f] = _base

_SOUND_ALIKE = {f"{n}": f"{n - 10}0" for n in range(13, 20)}  # 13 / 30, 14 / 40 ...
_SOUND_ALIKE |= {v: k for k, v in _SOUND_ALIKE.items()}


class _Word(str):
    """A word in small letters for comparing, with the way it was written for showing."""
    shown: str


def _tokens(text: str) -> list[str]:
    out = []
    for raw in re.findall(r"[^\W_]+(?:['’‘-][^\W_]+)*", unicodedata.normalize("NFKC", text or "")):
        word = _Word(normalize(raw))
        word.shown = "I" + raw[1:] if raw == "i" or raw.startswith(("i'", "i’")) else raw
        out.append(word)
    return out


def _show(words: list[str]) -> str:
    return " ".join(getattr(w, "shown", w) for w in words)


def _distance(a: str, b: str) -> int:
    """Edits between two words. Two letters in the wrong order count as one edit."""
    rows = [list(range(len(b) + 1))]
    for i, ca in enumerate(a, 1):
        row = [i]
        for j, cb in enumerate(b, 1):
            cost = min(rows[i - 1][j] + 1, row[j - 1] + 1, rows[i - 1][j - 1] + (ca != cb))
            if i > 1 and j > 1 and ca == b[j - 2] and a[i - 2] == cb:
                cost = min(cost, rows[i - 2][j - 2] + 1)
            row.append(cost)
        rows.append(row)
    return rows[-1][-1]


def _stems(word: str, ending: str) -> set[str]:
    """Base words that could give `word` with this ending (stopped -> stop, studies -> study, making -> make)."""
    if ending == "s":
        out = {word[:-1]} if word.endswith("s") and not word.endswith("ss") else set()
        if word.endswith("ies"):
            out.add(word[:-3] + "y")
        if re.search(r"(s|x|z|ch|sh|o)es$", word):
            out.add(word[:-2])
        return out
    if not word.endswith(ending) or len(word) <= len(ending) + 1:
        return set()
    cut = word[:-len(ending)]
    out = {cut, cut + "e"}
    if ending == "ed" and cut.endswith("i"):
        out.add(cut[:-1] + "y")
    if len(cut) > 2 and cut[-1] == cut[-2]:
        out.add(cut[:-1])
    return out


def _word_pair(given: str, right: str) -> tuple[str, str, str] | None:
    """(kind, English, Mongolian) for one word written in place of another."""
    pair_en, pair_mn = f"“{_show([given])}” should be “{_show([right])}”", f"«{_show([given])}» биш, «{_show([right])}»"
    if given.replace("'", "") == right.replace("'", ""):
        return "apostrophe", f"Your letters are right. Check the apostrophe: {pair_en}.", f"Үсгүүд зөв. Таслалыг (') шалгаарай: {pair_mn}."
    if given in ARTICLES and right in ARTICLES:
        return "article", f"The article is different: {pair_en}.", f"Артикль өөр байна: {pair_mn}."
    if given in BE and right in BE:
        return "be_form", f"The form of “be” is different: {pair_en}.", f"“Be” үйл үгийн хэлбэр өөр байна: {pair_mn}."
    if given in AUX and right in AUX:
        return "verb_form", f"The helping verb is different: {pair_en}.", f"Туслах үйл үг өөр байна: {pair_mn}."
    if given in PREPOSITIONS and right in PREPOSITIONS:
        return "preposition", f"The preposition is different: {pair_en}.", f"Угтвар үг өөр байна: {pair_mn}."
    if given.isdigit() and right.isdigit():
        if _SOUND_ALIKE.get(given) == right:
            return ("number", f"{given} and {right} sound almost the same. In {max(given, right, key=lambda x: x[0] == '1')} the end is strong, "
                    f"in {min(given, right, key=lambda x: x[0] == '1')} the start is strong.",
                    f"{given}, {right} хоёр бараг адил сонсогддог. Аль үе нь хүчтэй дуудагдаж байгааг сонсоорой.")
        return None
    if given in _stems(right, "s"):
        return "missing_s", f"The ending -s is missing: {pair_en}.", f"-s төгсгөл дутуу байна: {pair_mn}."
    if right in _stems(given, "s"):
        return "extra_s", f"There is no -s here: {pair_en}.", f"Энд -s төгсгөл хэрэггүй: {pair_mn}."
    for ending in ("ed", "ing"):
        if given in _stems(right, ending):
            return f"needs_{ending}", f"The ending -{ending} is missing: {pair_en}.", f"-{ending} төгсгөл дутуу байна: {pair_mn}."
        if right in _stems(given, ending):
            return "base_form", f"There is no -{ending} here: {pair_en}.", f"Энд -{ending} төгсгөл хэрэггүй: {pair_mn}."

    if given + "ly" == right or right + "ly" == given:
        return "adverb", f"You chose the right word, but this form is different: {pair_en}.", f"Үгээ зөв сонгосон ч хэлбэр нь өөр байна: {pair_mn}."

    def bases(w: str) -> set[str]:
        return {w, IRREGULAR_BASE.get(w, w)} | {IRREGULAR_BASE.get(x, x) for e in ("s", "ed", "ing") for x in _stems(w, e)}
    if given.endswith("ed") and _stems(given, "ed") & _stems(right, "ed"):
        return "spelling", f"Very close. Check the letters: {pair_en}.", f"Бараг зөв. Үсгээ шалгаарай: {pair_mn}."  # studyed, stoped
    if given not in IRREGULAR_BASE and {IRREGULAR_BASE.get(w) for w in _stems(given, "ed")} & {IRREGULAR_BASE.get(right, "")}:
        return "irregular", f"This verb doesn't take -ed: {pair_en}.", f"Энэ үйл үг -ed авдаггүй: {pair_mn}."
    if bases(given) & bases(right) and min(len(given), len(right)) >= 2:
        return "verb_form", f"You chose the right word, but this form is different: {pair_en}.", f"Үгээ зөв сонгосон ч хэлбэр нь өөр байна: {pair_mn}."
    size = min(len(given), len(right))
    if size >= 5 and given.isalpha() and right.isalpha() and _distance(given, right) <= (1 if size < 8 else 2):
        return "spelling", f"Very close. Check the letters: {pair_en}.", f"Бараг зөв. Үсгээ шалгаарай: {pair_mn}."
    return None


def _missing(words: list[str]) -> tuple[str, str, str]:
    text = _show(words)
    kind = ("missing_article" if set(words) <= ARTICLES else "missing_be" if len(words) == 1 and words[0] in BE
            else "missing_preposition" if set(words) <= PREPOSITIONS else "missing_word")
    return kind, f"You left out “{text}”.", f"«{text}» дутуу байна."


def _closest(given: list[str], accepted: list[str]) -> list[str]:
    options = [t for t in (_tokens(a) for a in accepted) if t]
    text = " ".join(given)
    return max(options, key=lambda t: SequenceMatcher(None, text, " ".join(t)).ratio(), default=[])


def _result(kind: str, en: str, mn: str) -> dict:
    return {"kind": kind, "en": en, "mn": mn}


_NOT_GIVEN = "not given"


def diagnose_not_given(given: str | None, right: str | None, recording: bool = False) -> dict | None:
    """True / False / Not Given and Yes / No / Not Given: which of the three was mixed up with which."""
    g, r = normalize(given or ""), normalize(right or "")
    known = {"true", "false", "yes", "no", _NOT_GIVEN}
    if g not in known or r not in known or g == r:
        return None
    where, where_mn = ("recording", "Бичлэгт") if recording else ("text", "Эхэд")
    if r == _NOT_GIVEN:
        need = "says the same thing" if g in ("true", "yes") else "says the opposite"
        need_mn = "яг ижил зүйл хэлсэн" if g in ("true", "yes") else "эсрэгээр нь хэлсэн"
        return _result("not_given_missed", f"For “{given}” you need a sentence that {need}. The {where} doesn't have one.",
                       f"«{given}» гэхийн тулд {need_mn} өгүүлбэр байх ёстой. {where_mn} тийм өгүүлбэр алга.")
    if g == _NOT_GIVEN:
        return _result("not_given_over", f"The {where} does give this information, in different words.",
                       f"{where_mn} энэ мэдээлэл өөр үгээр байгаа.")
    return _result("opposite", f"The {where} says the opposite of what you chose.",
                   f"{where_mn} таны сонгосны эсрэгээр хэлсэн байна.")


def diagnose(given: str | None, accepted: list[str], prompt: str = "", typed: bool = True) -> dict | None:
    """The one certain difference between `given` and the closest accepted answer: {"kind", "en", "mn"}, or None.
    `typed` is False for a chosen option, where a spelling comment makes no sense."""
    g = _tokens(given or "")
    if not g:
        return _result("blank", "You left this one empty.", "Энэ асуултыг хоосон орхисон байна.") if typed else None
    r = _closest(g, accepted)
    if not r:
        return None
    if typed:
        if g == r:
            return _result("punctuation", "Your words are right. Only the punctuation is different.", "Үгс чинь зөв. Зөвхөн цэг таслал өөр байна.")
        gap = re.split(r"_{2,}", prompt or "", maxsplit=1)
        if len(gap) == 2:
            before, after = _tokens(gap[0]), _tokens(gap[1])
            if len(before) + len(after) >= 2 and g == before + r + after:
                return _result("whole_sentence", "Your words are right, but write only the part that goes in the gap.",
                               "Үгс чинь зөв. Гэхдээ зөвхөн хоосон зайд орох хэсгийг бичнэ.")
            extra = (after and g == r + after[:len(g) - len(r)]) or (before and len(g) > len(r) and g == before[len(r) - len(g):] + r)
            if extra and len(g) > len(r):
                word = _show(g[len(r):] if g[:len(r)] == r else g[:len(g) - len(r)])
                return _result("repeats_prompt", f"“{word}” is already in the sentence, so don't write it again.",
                               f"«{word}» өгүүлбэрт аль хэдийн байгаа тул дахин бичихгүй.")
        if len(g) > 2 and g == _tokens(prompt):
            return _result("unchanged", "This is the same sentence as in the question. One part of it still has to change.",
                           "Энэ нь асуултад өгсөн өгүүлбэр хэвээрээ байна. Нэг хэсгийг нь өөрчлөх ёстой.")
    if typed and len(g) > 1 and g != r and sorted(g) == sorted(r):
        return _result("word_order", f"You have all the right words. Only the order is different: “{_show(r)}”.",
                       f"Бүх үг чинь зөв, зөвхөн дараалал нь өөр байна: «{_show(r)}».")
    ops = [(tag, g[a:b], r[c:d]) for tag, a, b, c, d in SequenceMatcher(None, g, r, autojunk=False).get_opcodes() if tag != "equal"]
    shared = len(r) > 1 and SequenceMatcher(None, g, r, autojunk=False).ratio() >= 0.5
    if len(ops) == 1:
        tag, wrote, right = ops[0]
        if tag == "insert" and typed:
            return _result(*_missing(right))
        if tag == "delete" and typed and len(wrote) <= 2:
            text = _show(wrote)
            return _result("extra_word", f"Take out “{text}”. The rest is right.", f"«{text}» илүү байна. Бусад нь зөв.")
        if tag == "replace" and len(wrote) == len(right) == 1:
            found = _word_pair(wrote[0], right[0])
            if found and (typed or found[0] not in ("spelling", "number")):
                return _result(*found)
    if shared and typed and len(r) >= 4 and len(ops) <= 2:
        # A whole sentence with one or two different places: point at them.
        en = [f"“{_show(w)}” should be “{_show(x)}”" if w and x else f"“{_show(x)}” is missing" if x else f"“{_show(w)}” is not needed" for _, w, x in ops]
        mn = [f"«{_show(w)}» биш, «{_show(x)}»" if w and x else f"«{_show(x)}» дутуу" if x else f"«{_show(w)}» илүү" for _, w, x in ops]
        return _result("part", f"Look at {'this part' if len(ops) == 1 else 'these two parts'}: {', and '.join(en)}.",
                       f"{'Энэ хэсгийг' if len(ops) == 1 else 'Энэ хоёр хэсгийг'} хараарай: {'; '.join(mn)}.")
    return None


# kind -> (what the mistakes have in common, what to do next time), in English and Mongolian
_FOCUS: dict[str, tuple[str, str, str, str]] = {
    "missing_s": ("the ending -s is missing", "Before you check, look at each verb after he, she or it, and at each plural noun.",
                  "-s төгсгөл дутуу", "Шалгахын өмнө he, she, it-ийн ард орсон үйл үг болон олон тооны нэр үг бүрийг хараарай."),
    "extra_s": ("there is an -s that is not needed", "Ask who does it. After I, you, we and they, and after does or did, the verb has no -s.",
                "илүү -s бичсэн", "Хэн хийж байгааг асуугаарай. I, you, we, they болон does, did-ийн дараа үйл үг -s авдаггүй."),
    "needs_ed": ("the ending -ed is missing", "Look at the words around it. A past time like yesterday, or have, has or was before the verb, often asks for -ed.",
                 "-ed төгсгөл дутуу", "Эргэн тойрны үгийг хараарай. Yesterday гэх мэт өнгөрсөн цаг, эсвэл өмнө нь have, has, was байвал ихэвчлэн -ed хэрэгтэй."),
    "needs_ing": ("the ending -ing is missing", "Look at the word before it. That word often decides whether you need -ing.",
                  "-ing төгсгөл дутуу", "Өмнөх үгийг нь хараарай. -ing хэрэгтэй эсэхийг ихэвчлэн тэр үг шийддэг."),
    "adverb": ("the choice between words like quick and quickly", "Ask what the word describes. A thing takes quick, an action takes quickly.",
               "quick, quickly зэрэг хэлбэрийг андуурсан", "Тэр үг юуг тодорхойлж байгааг асуугаарай. Юмыг бол quick, үйлдлийг бол quickly."),
    "base_form": ("there is an ending that is not needed", "After to, can, will, do and did, use the verb with nothing added.",
                  "илүү төгсгөл залгасан", "To, can, will, do, did-ийн дараа үйл үгийг юу ч залгахгүйгээр хэрэглэнэ."),
    "verb_form": ("the verb is right but its form is not", "Decide the time first (now, before, always), then choose the form.",
                  "үйл үг зөв ч хэлбэр нь буруу", "Эхлээд цагийг нь (одоо, өмнө, үргэлж) тодорхойлоод дараа нь хэлбэрээ сонгоорой."),
    "irregular": ("the verb does not take -ed", "Say its three forms aloud a few times, for example buy, bought, bought.",
                  "-ed авдаггүй үйл үгэнд -ed залгасан", "Гурван хэлбэрийг нь хэдэн удаа чанга хэлээрэй, жишээ нь buy, bought, bought."),
    "be_form": ("the form of “be” does not match", "Find who or what the sentence is about, then choose am, is, are, was or were.",
                "“be” үйл үг таарахгүй байна", "Өгүүлбэр хэн, юуны тухай болохыг олоод am, is, are, was, were-ээс сонгоорой."),
    "missing_be": ("a form of “be” is missing", "Mongolian can leave this word out, English can't. Check that every sentence has a verb.",
                   "“be” үйл үг дутуу", "Монголоор «Би оюутан» гэж болдог ч англиар болохгүй: I am a student. Өгүүлбэр бүрд үйл үг байгаа эсэхийг шалгаарай."),
    "article": ("a, an and the are mixed up", "Ask: does the reader already know which one? If yes, use the. If not, use a or an.",
                "a, an, the андуурсан", "Аль нь болохыг уншигч аль хэдийн мэдэж байна уу гэж асуугаарай. Мэдэж байвал the, үгүй бол a эсвэл an."),
    "missing_article": ("a, an or the is missing", "Mongolian has no such word, so it is easy to miss. Look at each noun and ask: which one?",
                        "a, an, the дутуу", "Монгол хэлэнд ийм үг байдаггүй болохоор амархан мартагддаг. Нэр үг бүрийг хараад «аль нь вэ?» гэж асуугаарай."),
    "preposition": ("the small word (in, on, at, to) is different", "Learn it together with its neighbour: on Monday, at six, good at.",
                    "in, on, at, to зэрэг угтвар үг өөр", "Хажуугийн үгтэй нь хамт цээжлээрэй: on Monday, at six, good at."),
    "missing_preposition": ("a small word (in, on, at, to) is missing", "Learn the verb with its small word: listen to, wait for, go to.",
                            "in, on, at, to зэрэг угтвар үг дутуу", "Үйл үгийг угтвар үгтэй нь хамт цээжлээрэй: listen to, wait for, go to."),
    "missing_word": ("a word is missing", "Read your answer aloud, slowly, before you check it.",
                     "нэг үг дутуу", "Шалгахын өмнө хариултаа чанга, удаан уншаарай."),
    "extra_word": ("there is one word too many", "Read the whole sentence with your answer in it before you check.",
                   "нэг үг илүү", "Шалгахын өмнө хариултаа оруулаад өгүүлбэрээ бүтнээр нь уншаарай."),
    "word_order": ("the words are right but the order is not", "Find the subject and the verb first. In a question, the helping verb comes before the subject.",
                   "үгс зөв ч дараалал нь буруу", "Эхлээд өгүүлэгдэхүүн, үйл үгээ олоорой. Асуулт өгүүлбэрт туслах үйл үг өгүүлэгдэхүүний өмнө ордог."),
    "spelling": ("you knew the word but one or two letters were wrong", "Write each of these words three times without looking.",
                 "үгээ мэдсэн ч нэг, хоёр үсэг алдсан", "Эдгээр үгийг харахгүйгээр гурван удаа бичээрэй."),
    "not_given_missed": ("the text doesn't say it, and you chose an answer anyway", "Put your finger on the sentence that proves your answer. If you can't find one, choose Not Given.",
                         "эхэд байхгүй зүйлд хариулт сонгосон", "Хариултыг чинь батлах өгүүлбэрийг хуруугаараа заагаарай. Олдохгүй бол Not Given."),
    "not_given_over": ("you chose Not Given, but the answer was there in other words", "Before you choose Not Given, look for a synonym of each key word.",
                       "Not Given гэж сонгосон ч хариулт нь өөр үгээр байсан", "Not Given сонгохын өмнө түлхүүр үг бүрийн ойролцоо утгатай үгийг хайгаарай."),
    "opposite": ("the text says the opposite of what you chose", "Look for small words that turn the meaning around: not, only, before, less.",
                 "эхэд сонгосны чинь эсрэгээр хэлсэн", "Утгыг эргүүлдэг жижиг үгсийг хараарай: not, only, before, less."),
    "blank": ("the answer is empty", "Write your best guess next time. A guess shows you what to study, an empty line doesn't.",
              "хариулт хоосон", "Дараагийн удаа таамгаараа ч болов бичээрэй. Таамаг юуг давтахыг харуулна, хоосон зай харуулахгүй."),
}
_FOCUS["apostrophe"] = ("the apostrophe is missing or in the wrong place", "Put it where a letter is gone: do not, don't.",
                        "таслал (') дутуу эсвэл буруу газар байна", "Үсэг хасагдсан газарт таслал тавина: do not, don't.")


def focus(kinds: list[str | None]) -> dict | None:
    """The cause that at least two wrong answers of one exercise share, with one thing to check next time.
    `kinds` has one entry for each wrong answer (None when the cause is not known)."""
    known = Counter(k for k in kinds if k in _FOCUS)
    if not known:
        return None
    kind, count = known.most_common(1)[0]
    if count < 2:
        return None
    en, do_en, mn, do_mn = _FOCUS[kind]
    total = len(kinds)
    if count == total:
        start_en, start_mn = ("Both mistakes have" if total == 2 else f"All {total} mistakes have"), ("Хоёр алдаа хоёулаа" if total == 2 else f"{total} алдаа бүгд")
    else:
        start_en, start_mn = f"{count} of your {total} mistakes have", f"{total} алдааны {count} нь"
    return {"kind": kind, "count": count, "total": total,
            "en": f"{start_en} the same cause: {en}. {do_en}", "mn": f"{start_mn} нэг шалтгаантай: {mn}. {do_mn}"}


def improvement(missed: int, fixed: int) -> dict | None:
    """Progress on a second try: `missed` answers were wrong last time and `fixed` of them are right now."""
    if not fixed:
        return None
    if fixed == missed:
        en = "You missed one answer last time. It is right now." if missed == 1 else f"You missed {missed} answers last time. All {missed} are right now."
        mn = "Өмнө нь алдсан нэг хариултаа засчээ." if missed == 1 else f"Өмнө нь алдсан {missed} хариултаа бүгдийг нь засчээ."
    else:
        en = f"You missed {missed} answers last time. {fixed} of them {'is' if fixed == 1 else 'are'} right now, {missed - fixed} to go."
        mn = f"Өмнө нь алдсан {missed} хариултаас {fixed}-ийг нь засчээ. {missed - fixed} үлдлээ."
    return {"fixed": fixed, "missed": missed, "en": en, "mn": mn}
