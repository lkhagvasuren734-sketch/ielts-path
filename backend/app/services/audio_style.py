"""Audio standards for the lesson listening recordings (pure logic, no network): speed and accents by level, a distinct voice for every
character, pauses, and spoken forms of numbers, times, prices, dates and a few Mongolian names, so the synthesised voice reads them naturally.

Chirp 3 HD speaks four English accents (British, American, Australian, Indian). The plan asks for up to six at C1-C2; the other two need a second
speech provider, so the accent lists stop at four until one is added (add the locale to ACCENT_VOICES and to LEVEL_ACCENTS)."""
import hashlib
import re

LEVEL_SPEED = {"A0": 0.75, "A1": 0.75, "A2": 0.85, "B1": 0.95, "B2": 1.00, "C1": 1.05, "C2": 1.05}
LEVEL_PAUSE_MS = {"A0": 1000, "A1": 900, "A2": 800, "B1": 700, "B2": 600, "C1": 500, "C2": 500}
# accents offered at each level (British first), as Google locale codes
LEVEL_ACCENTS = {"A0": ["en-GB", "en-US"], "A1": ["en-GB", "en-US"], "A2": ["en-GB", "en-US", "en-AU"],
                 "B1": ["en-GB", "en-US", "en-AU", "en-IN"], "B2": ["en-GB", "en-US", "en-AU", "en-IN"],
                 "C1": ["en-GB", "en-US", "en-AU", "en-IN"], "C2": ["en-GB", "en-US", "en-AU", "en-IN"]}
ACCENT_NAME = {"en-GB": "British", "en-US": "American", "en-AU": "Australian", "en-IN": "Indian"}
FEMALE_NAMES = ["Aoede", "Kore", "Leda", "Zephyr", "Sulafat", "Vindemiatrix", "Achernar", "Gacrux"]
MALE_NAMES = ["Charon", "Puck", "Orus", "Fenrir", "Achird", "Algieba", "Enceladus", "Schedar"]
DEFAULT_LEVEL = "B1"

# phrase -> IPA, passed to Google as a custom pronunciation (dropped automatically if the API refuses it)
PRONUNCIATIONS = {"Ulaanbaatar": "ˈʊlɑːnˌbɑːtɑːr", "Khovd": "ˈxɔvd", "Darkhan": "ˈdɑːrxɑːn", "Erdenet": "ˈɛrdɛnɛt", "Naadam": "ˈnɑːdɑːm",
                  "Tuya": "ˈtuːjɑː", "Bolor": "ˈbɔlɔr", "Oyunaa": "ˈɔjʊnɑː", "Nara": "ˈnɑːrɑː", "Gobi": "ˈɡoʊbi", "tugrik": "ˈtuːɡrɪk"}

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
_ORD = {"one": "first", "two": "second", "three": "third", "five": "fifth", "eight": "eighth", "nine": "ninth", "twelve": "twelfth"}


def say_int(n: int) -> str:
    if n < 0:
        return "minus " + say_int(-n)
    if n < 20:
        return _ONES[n]
    if n < 100:
        return _TENS[n // 10] + ("-" + _ONES[n % 10] if n % 10 else "")
    if n < 1000:
        return _ONES[n // 100] + " hundred" + (" and " + say_int(n % 100) if n % 100 else "")
    for unit, name in ((10**9, "billion"), (10**6, "million"), (10**3, "thousand")):
        if n >= unit:
            rest = n % unit
            return say_int(n // unit) + " " + name + ((" and " if rest < 100 else " ") + say_int(rest) if rest else "")
    return str(n)


def _ordinal(n: int) -> str:
    words = say_int(n)
    head, _, last = words.rpartition(" ")
    last2 = last.rsplit("-", 1)
    base = last2[-1]
    if base in _ORD:
        o = _ORD[base]
    elif base.endswith("y"):
        o = base[:-1] + "ieth"
    else:
        o = base + "th"
    last2[-1] = o
    return (head + " " if head else "") + "-".join(last2)


def _year(n: int) -> str:
    if 2000 <= n <= 2009:
        return "two thousand" + (" and " + _ONES[n - 2000] if n > 2000 else "")
    return say_int(n // 100) + " " + (say_int(n % 100) if n % 100 >= 10 else ("oh " + _ONES[n % 100] if n % 100 else "hundred"))


def speakable(text: str) -> str:
    """Numbers, times, prices, dates and percentages written out in words, the way a speaker says them."""
    t = text
    t = re.sub(r"\b(\d{1,2}):(\d{2})\b", lambda m: (say_int(int(m[1])) + (" o'clock" if m[2] == "00" else " oh " + say_int(int(m[2])) if m[2][0] == "0" else " " + say_int(int(m[2])))), t)
    t = re.sub(r"\$\s?(\d[\d,]*)", lambda m: say_int(int(m[1].replace(",", ""))) + " dollars", t)
    t = re.sub(r"\b(\d+)(st|nd|rd|th)\b", lambda m: _ordinal(int(m[1])), t)
    t = re.sub(r"\b(\d+(?:\.\d+)?)\s?%", lambda m: speakable(m[1]) + " per cent", t)
    t = re.sub(r"\b(\d+)\.(\d+)\b", lambda m: say_int(int(m[1])) + " point " + " ".join(_ONES[int(d)] for d in m[2]), t)
    t = re.sub(r"\b(1[1-9]\d\d|20[0-9]\d)\b(?![,\d])", lambda m: _year(int(m[1])) if not re.search(r"\b(?:for|about|only|over|costs?|price|pay)\s+$", t[: m.start()]) else say_int(int(m[1])), t)
    t = re.sub(r"\b\d{1,3}(?:,\d{3})+\b", lambda m: say_int(int(m[0].replace(",", ""))), t)
    t = re.sub(r"\b\d+\b", lambda m: say_int(int(m[0])), t)
    return t


def _h(*parts) -> int:
    return int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()[:8], 16)


def accents_for(level: str) -> list[str]:
    return LEVEL_ACCENTS.get(level, LEVEL_ACCENTS[DEFAULT_LEVEL])


def plan_voices(speakers: list[str], genders: dict[str, str | None], level: str, key: str, explicit: dict[str, str] | None = None) -> dict[str, str]:
    """One voice per character: the gender of the character, a different voice for every speaker, and the recording's accent
    (from B2 a second speaker may have a different accent, as in real international conversation)."""
    accents = accents_for(level)
    base = _h("accent", key) % len(accents)
    out = dict(explicit or {})
    used: set[str] = set(out.values())
    last = None
    for n, sp in enumerate(speakers):
        if sp in out:
            continue
        g = genders.get(sp) or (("m" if last == "f" else "f") if last else "f")
        accent = accents[(base + (1 if n == 1 and level in ("B2", "C1", "C2") and _h("mix", key) % 2 else 0)) % len(accents)]
        names = FEMALE_NAMES if g == "f" else MALE_NAMES
        start = _h("voice", key, sp)
        pick = next((f"{accent}-Chirp3-HD-{names[(start + i) % len(names)]}" for i in range(len(names))
                     if f"{accent}-Chirp3-HD-{names[(start + i) % len(names)]}" not in used
                     and not any(u.endswith(names[(start + i) % len(names)]) for u in used)), f"{accent}-Chirp3-HD-{names[start % len(names)]}")
        out[sp] = pick
        used.add(pick)
        last = g
    return out


def young_voice(level: str, key: str, gender: str) -> str:
    """The youngest-sounding Google voice for a boy (Puck) or a girl (Leda) in the recording's accent."""
    accents = accents_for(level)
    accent = accents[_h("accent", key) % len(accents)]
    return f"{accent}-Chirp3-HD-{'Puck' if gender == 'm' else 'Leda'}"


def pronunciations_in(text: str) -> list[dict]:
    return [{"phrase": p, "phoneticEncoding": "PHONETIC_ENCODING_IPA", "pronunciation": ipa} for p, ipa in PRONUNCIATIONS.items() if re.search(rf"\b{p}\b", text)]
