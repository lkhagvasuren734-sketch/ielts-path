"""Who is speaking: gender, age and situation of a script's characters, worked out from the speaker label.

Used for every provider: the gender picks a man's or woman's voice, the age keeps a boy, a student or a grandfather from sounding
like a middle-aged presenter, and the situation (a host, a lecturer, a doctor against a friend, a customer) picks a formal or an
everyday speaking style where the provider can tell the voices apart (ElevenLabs)."""
import re

FEMALE_NAMES = set("""ann anna amy alice alicia anu ariuna bella carla catherine charlotte chloe clara claire diana dina elena ella emily emma eva eve fiona freya grace hannah helen
isabel isabella jane jessica julia kate katie laura lena lila lily lisa lucy maria mary maya megan mia michelle mina nadia naomi natalie nina nora olivia priya rachel rebecca rose ruth sara
sarah sofia sophie susan tina vera victoria zara zoe amina aisha fatima leila yuki mei lin sakura hana ingrid katya olga irina anya""".split())
MALE_NAMES = set("""adam ahmed alan alex ali andrew ben boris brian carlos chris daniel dan david edward ethan frank george greg henry hugo ian jack jacob james jason joel john jonas joseph kai
kevin leo liam luke marco mark martin matt michael mike noah oliver omar oscar paul peter raj ravi richard robert ryan sam simon stefan thomas tim tom victor william yusuf zhang
hiroshi kenji takeshi ivan dmitri sergei pavel carl nick eric""".split())
FEMALE_WORDS = {"mrs", "ms", "miss", "mother", "mum", "mom", "sister", "grandma", "grandmother", "granny", "waitress", "woman", "girl", "spokeswoman", "actress", "hostess", "lady", "aunt", "daughter", "wife"}
MALE_WORDS = {"mr", "sir", "father", "dad", "brother", "grandad", "grandpa", "grandfather", "spokesman", "waiter", "boy", "man", "gentleman", "uncle", "son", "husband"}
CHILD_WORDS = {"boy", "girl", "child", "kid", "son", "daughter"}
YOUNG_WORDS = {"student", "applicant", "trainee", "intern", "new", "teenager", "teen", "undergraduate"}
SENIOR_WORDS = {"grandad", "grandpa", "grandfather", "grandma", "grandmother", "granny", "retired", "elderly", "pensioner"}
FORMAL_WORDS = {"chair", "host", "presenter", "newsreader", "lecturer", "professor", "prof", "dr", "doctor", "interviewer", "official", "spokesman", "spokeswoman",
                "reporter", "officer", "manager", "director", "registrar", "curator", "announcer", "narrator", "consultant", "adviser", "analyst", "economist",
                "historian", "delegate", "negotiator", "author", "critic", "executive", "founder", "lawyer", "psychologist", "coordinator", "conductor", "guide",
                "organiser", "researcher", "archivist", "auditor", "architect", "tutor", "secretary", "receptionist", "clerk", "agent"}
# opening words of a sentence that only looks like "Speaker:" ("One last thing: ...", "Now consider this: ...")
NOT_A_NAME = {"one", "now", "we", "finally", "first", "next", "remember", "let", "here", "so", "then", "today", "please", "also", "another", "last", "lastly",
              "second", "third", "a", "the", "note", "important", "notice", "listen", "look", "imagine", "consider", "tip", "example"}


def _words(label: str) -> list[str]:
    return re.findall(r"[a-z']+", label.lower())


def gender(label: str) -> str | None:
    w = _words(label)
    for x in w:
        if x in FEMALE_WORDS:
            return "f"
        if x in MALE_WORDS:
            return "m"
    for x in w:
        if x in FEMALE_NAMES:
            return "f"
        if x in MALE_NAMES:
            return "m"
    return None


def age(label: str) -> str:
    w = set(_words(label))
    if w & CHILD_WORDS and not w & SENIOR_WORDS:
        return "child"
    if w & SENIOR_WORDS:
        return "senior"
    if w & YOUNG_WORDS:
        return "young"
    return "adult"


def formal(label: str) -> bool:
    return bool(set(_words(label)) & FORMAL_WORDS)


def canonical_labels(labels: list[str]) -> dict[str, str]:
    """One person, one label: "Chen" and "Professor Chen" are the same speaker (the longer label wins)."""
    out = {}
    for a in labels:
        longer = [b for b in labels if b != a and a and b.lower().endswith(" " + a.lower())]
        out[a] = max(longer, key=len) if longer else a
    return out


def is_sentence_opener(label: str) -> bool:
    w = _words(label)
    return len(w) >= 2 and w[0] in NOT_A_NAME
