"""Fuller grammar explanations for beginners, applied over the rule blocks the units were first seeded with.

Each entry replaces the "rule" blocks of one grammar unit (matched by module slug); examples, common mistakes, tips and
exercises stay as they are. Written for learners who meet the topic for the first time: every rule has its reason, a
spelling or sound pattern, and examples. Safe to repeat: a unit already holding these blocks is left alone."""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import LessonContent, Module
from app.models.enums import ContentBlockType as B

GROUPS = [  # irregular verbs by pattern: (title en, title mn, [(base, past simple, past participle)])
    ("All three forms are the same", "Гурван хэлбэр нь адилхан",
     [("cut", "cut", "cut"), ("hit", "hit", "hit"), ("put", "put", "put"), ("let", "let", "let"), ("shut", "shut", "shut"), ("cost", "cost", "cost"),
      ("read", "read", "read")]),
    ("The 2nd and 3rd forms are the same", "2, 3-р хэлбэр нь адилхан",
     [("buy", "bought", "bought"), ("bring", "brought", "brought"), ("think", "thought", "thought"), ("catch", "caught", "caught"),
      ("teach", "taught", "taught"), ("have", "had", "had"), ("make", "made", "made"), ("say", "said", "said"), ("pay", "paid", "paid"),
      ("send", "sent", "sent"), ("spend", "spent", "spent"), ("build", "built", "built"), ("lose", "lost", "lost"), ("leave", "left", "left"),
      ("meet", "met", "met"), ("sit", "sat", "sat"), ("stand", "stood", "stood"), ("find", "found", "found"), ("feel", "felt", "felt"),
      ("keep", "kept", "kept"), ("sleep", "slept", "slept"), ("tell", "told", "told"), ("sell", "sold", "sold"), ("get", "got", "got"),
      ("hold", "held", "held")]),
    ("All three forms are different", "Гурван хэлбэр нь өөр өөр",
     [("go", "went", "gone"), ("see", "saw", "seen"), ("do", "did", "done"), ("eat", "ate", "eaten"), ("take", "took", "taken"),
      ("give", "gave", "given"), ("write", "wrote", "written"), ("drink", "drank", "drunk"), ("begin", "began", "begun"),
      ("speak", "spoke", "spoken"), ("know", "knew", "known"), ("drive", "drove", "driven"), ("fly", "flew", "flown"),
      ("swim", "swam", "swum"), ("wear", "wore", "worn"), ("break", "broke", "broken"), ("choose", "chose", "chosen"),
      ("forget", "forgot", "forgotten")]),
    ("1st and 3rd forms are the same", "1, 3-р хэлбэр нь адилхан", [("come", "came", "come"), ("run", "ran", "run"), ("become", "became", "become")]),
]


def _list(verbs, v3: bool) -> str:
    return "\n".join(f"{a} → {b} → {c}" if v3 else f"{a} → {b}" for a, b, c in verbs)


def past_simple_rules(v3: bool) -> list[tuple[str, str, str]]:
    rules = [
        ("When do we use the Past Simple?",
         "We use the Past Simple for actions that are finished. We know when they happened, or the time is clear.\n"
         "I visited my grandmother yesterday.\nShe lived in Bristol in 2019.\nWe watched a film two days ago.\n"
         "Time words: yesterday, last night, last week, last year, two days ago, in 2019, when I was a child.",
         "Past Simple нь дууссан үйлдэлд хэрэглэгдэнэ. Хэзээ болсон нь мэдэгдэж байдаг эсвэл ойлгогдоно: өчигдөр, өнгөрсөн долоо хоногт, 2 өдрийн өмнө, 2019 онд. "
         "Монголоор «-сан, -сэн, -лаа» гэж төгсөх өгүүлбэр үүнтэй таарна: Би өчигдөр эмээ дээрээ очсон."),
        ("The forms of a verb" if v3 else "Two forms: base and past",
         ("Every English verb has three forms:\n1st form (base): work, go\n2nd form (Past Simple): worked, went\n3rd form (past participle): worked, gone\n"
          "In the Past Simple we use only the 2nd form. The 3rd form is for later (the Present Perfect and the passive).\n"
          "Regular verbs: the 2nd and 3rd forms are the same (-ed). Irregular verbs: they often change: go – went – gone.")
         if v3 else
         ("Every verb has a base form (work, go) and a past form (worked, went). In the Past Simple we use the past form.\n"
          "Regular verbs make the past form with -ed. Irregular verbs change in a different way: go → went."),
         ("Англи үйл үг бүр гурван хэлбэртэй: 1-р хэлбэр (үндсэн): work, go. 2-р хэлбэр (Past Simple): worked, went. 3-р хэлбэр (past participle): worked, gone. "
          "Past Simple-д зөвхөн 2-р хэлбэрийг хэрэглэнэ. 3-р хэлбэрийг дараа нь Present Perfect болон passive дээр үзнэ. "
          "Дүрмийн үйл үгийн 2, 3-р хэлбэр хоёулаа -ed залгасан адилхан хэлбэр. Дүрмийн бус үйл үгийн хэлбэр ихэнхдээ өөрчлөгддөг: go – went – gone.")
         if v3 else
         "Үйл үг бүр үндсэн хэлбэртэй (work, go) ба өнгөрсөн хэлбэртэй (worked, went). Past Simple-д өнгөрсөн хэлбэрийг хэрэглэнэ. "
         "Дүрмийн үйл үг -ed авна, дүрмийн бус үйл үг өөрөөр өөрчлөгдөнө: go → went."),
        ("Regular verbs: add -ed",
         "Most regular verbs just add -ed:\nwork → worked\nplay → played\nwatch → watched\nlisten → listened\nclean → cleaned",
         "Ихэнх дүрмийн үйл үгэнд зүгээр л -ed залгана. Үйл үгийн утга өөрчлөгдөхгүй, зөвхөн өнгөрсөн цаг болно. Ямар ч хүнд (I, you, he, she, we, they) адилхан хэлбэр хэрэглэнэ: I worked, she worked, they worked."),
        ("Spelling rule 1: verbs ending in -e",
         "If the verb already ends in -e, add only -d:\nlive → lived\nlike → liked\nlove → loved\nmove → moved\nuse → used\nlive → lived (not 'liveed')",
         "Үйл үг -e-ээр төгссөн бол зөвхөн -d залгана: live → lived. 'liveed' гэж бичихгүй, учир нь e үсэг аль хэдийн байна."),
        ("Spelling rule 2: consonant + y → -ied",
         "If the verb ends in a consonant + y, change y to i and add -ed:\nstudy → studied\ntry → tried\ncarry → carried\ncry → cried\nworry → worried\n"
         "But if there is a vowel (a, e, o) before y, just add -ed:\nplay → played\nenjoy → enjoyed\nstay → stayed",
         "Үйл үг гийгүүлэгч + y-ээр төгссөн бол y-г i болгоод -ed залгана: study → studied, try → tried. Гийгүүлэгч гэдэг нь a, e, i, o, u биш үсэг (t, d, r гэх мэт). "
         "Харин y-ийн өмнө эгшиг (a, e, o) байвал y хэвээрээ, зөвхөн -ed залгана: play → played, enjoy → enjoyed. Яагаад? Дуудлагыг тогтвортой байлгахын тулд."),
        ("Spelling rule 3: short verbs double the last letter",
         "If a short verb (one syllable) ends in consonant + vowel + consonant, double the last consonant:\nstop → stopped\nplan → planned\n"
         "drop → dropped\nshop → shopped\nchat → chatted\n"
         "Do not double w, x or y: show → showed, fix → fixed, stay → stayed.\n"
         "Longer verbs usually do not double: visit → visited, open → opened, listen → listened.",
         "Нэг үет, «гийгүүлэгч + эгшиг + гийгүүлэгч»-ээр төгссөн богино үйл үгэнд сүүлийн гийгүүлэгчийг давхарлана: stop → stopped, plan → planned. "
         "Шалтгаан нь эгшгийг богино дуудахын тулд (stoped гэвэл урт «о» болно). w, x, y-г давхарладаггүй: show → showed, fix → fixed. "
         "Урт үйл үг ихэнхдээ давхарлахгүй: visit → visited, open → opened."),
        ("How we say -ed",
         "The ending -ed has three sounds:\n/t/ after sounds like k, p, s, ch, sh: worked, stopped, watched, washed\n"
         "/d/ after most other sounds: played, lived, cleaned, called\n/ɪd/ (an extra syllable) after t or d: wanted, needed, visited, decided",
         "-ed нь гурван янзаар дуудагдана. К, п, с, ч, ш зэрэг дуу гарсны дараа /т/: worked, stopped. Бусад ихэнх дууны дараа /д/: played, lived. "
         "t эсвэл d-ээр төгссөн үйл үгийн дараа нэмэлт үетэй /ɪd/: wanted, needed, visited («вонтид», «нийдид»)."),
    ]
    labels = ["they do not change", "bought, made, told, left, found…", "went, saw, ate, wrote…", "came, ran, became"]
    groups = [(labels[i], g[1], g[2]) for i, g in enumerate(GROUPS)]
    if not v3:  # A1: no 3rd form, so the last small group joins the "different" one
        groups[2] = (groups[2][0], groups[2][1], groups[2][2] + groups[3][2])
        groups = groups[:3]
    for n, (label, mn_t, verbs) in enumerate(groups, 1):
        intro = ("These verbs do not change at all: the past is the same as the base.\n" if n == 1 else
                 "These verbs do not take -ed. Learn them in groups" + (" (1st → 2nd → 3rd form)" if v3 else " (base → past)") + ":\n")
        extra = "\nread is written the same but said differently: /riːd/ now, /red/ in the past." if n == 1 else ""
        rules.append((f"Irregular verbs {n}: {label}", intro + _list(verbs, v3) + extra,
                      f"Дүрмийн бус үйл үг -ed авдаггүй тул цээжлэх хэрэгтэй. Бүлэглэж цээжилбэл амархан: энэ бол {n}-р бүлэг ({mn_t}). "
                      "Өдөр бүр 3-5 үйл үг цээжилбэл нэг сарын дотор бүгдийг сурна. Эхлээд хамгийн түгээмэл нь: go, have, see, buy, make, take, eat."))
    rules += [
        ("The verb be: was and were",
         "The verb be has two past forms:\nI / he / she / it → was\nyou / we / they → were\n"
         "Negative: wasn't, weren't. Question: Was she at home? Were you tired?\nWe do not use did with was / were:\n"
         "I was at school. I wasn't at home. Were you ill?",
         "be үйл үг өнгөрсөн цагт хоёр хэлбэртэй: I / he / she / it → was; you / we / they → were. Үгүйсгэл wasn't, weren't. Асуулт Was she...? Were you...? "
         "was / were-тэй did хэрэглэхгүй: 'Did you were tired?' биш, 'Were you tired?'."),
        ("Negatives: did not + base verb",
         "Make a negative with didn't (did not) + the 1st form:\nI didn't go to school. (not 'I didn't went')\nShe didn't like the film.\nThey didn't have time.\n"
         "Why? The word did already shows the past, so the main verb goes back to its base form.",
         "Үгүйсгэхдээ didn't (did not) + үйл үгийн 1-р (үндсэн) хэлбэр хэрэглэнэ: I didn't go. Яагаад went биш юм бэ? Өнгөрсөн цагийг did гэдэг үг аль хэдийн илэрхийлсэн тул үндсэн үйл үг "
         "өөрийн анхны хэлбэрт буцна. Энэ бол хамгийн түгээмэл алдаа: 'didn't went', 'didn't liked' гэж бичихгүй."),
        ("Questions: Did + subject + base verb",
         "Make a question with Did + subject + the 1st form:\nDid you go to the market? — Yes, I did. / No, I didn't.\nDid she call you?\n"
         "With question words: What did you buy? Where did they go? When did he arrive?\n"
         "Again the main verb is in the base form: Did she buy it? (not 'Did she bought it?').\n"
         "Exception: if the question word is the subject, do not use did: Who called you? What happened?",
         "Асуухдаа Did + хэн/юу + үйл үгийн 1-р хэлбэр: Did you go? Хариулт богино: Yes, I did. / No, I didn't. Асуух үгтэй: What did you buy? Where did they go? "
         "Энд ч үндсэн үйл үг 1-р хэлбэртэй: 'Did she bought' биш 'Did she buy'. Онцгой тохиолдол: асуух үг өөрөө хэн/юу гэсэн өгүүлэгдэхүүн бол did хэрэглэхгүй: Who called you?"),
        ("A quick way to make a Past Simple sentence",
         "1. Is the action finished? Is there a past time word (yesterday, last week, ago)? If yes, use the Past Simple.\n"
         "2. Positive sentence: is the verb regular? Add -ed (check the spelling rules). Irregular? Use the 2nd form from the list.\n"
         "3. Negative or question: use did / didn't and the 1st form of the verb.\n"
         "Check: yesterday I went (positive) → I didn't go (negative) → Did you go? (question).",
         "Хурдан арга: 1) Үйлдэл дууссан уу, өнгөрсөн цагийн үг (yesterday, last week, ago) байна уу? Тийм бол Past Simple. 2) Эерэг өгүүлбэр: дүрмийн үйл үг бол -ed (бичих дүрмээ шалга), "
         "дүрмийн бус бол жагсаалтаас 2-р хэлбэрийг ав. 3) Үгүйсгэл, асуулт: did / didn't + 1-р хэлбэр. Жишээ: I went → I didn't go → Did you go?"),
    ]
    return rules


def _pick(prefixes: tuple[str, ...], v3: bool = False):
    """The parts of the Past Simple explanation that fit a narrower unit (A0 regular / irregular verbs)."""
    return lambda: [r for r in past_simple_rules(v3) if r[0].startswith(prefixes)]


PATCHES = {
    "past-simple": lambda: past_simple_rules(True),       # A2
    "a1-past-simple": lambda: past_simple_rules(False),   # A1
    "a0-past-simple-regular": _pick(("When do we use", "Two forms", "Regular verbs", "Spelling rule", "How we say", "Negatives", "Questions")),
    "a0-past-simple-irregular": _pick(("When do we use", "Two forms", "Irregular verbs", "Negatives", "Questions", "A quick way")),
}
from app.seed import grammar_a0, grammar_a1, grammar_a2, grammar_b1  # noqa: E402

for _data in (grammar_a0.DATA, grammar_a1.DATA, grammar_a2.DATA, grammar_b1.DATA):
    for _slug, _rules in _data.items():
        PATCHES[_slug] = (lambda r=_rules: r)

# A1 units that repeat an A0 topic use the same explanation
for _a1, _a0 in {"be-and-basic-sentences": "a0-hello-be", "a1-this-that": "a0-this-that-prices", "a1-possessives": "a0-possessives",
                 "a1-can": "a0-can-like-ing", "present-continuous": "a0-present-continuous",
                 "a1-was-were": "a0-was-were", "a1-going-to": "a0-going-to"}.items():
    PATCHES[_a1] = PATCHES[_a0]
PATCHES["present-simple"] = lambda: grammar_a0.DATA["a0-present-simple-i-you-we"][:-1] + grammar_a0.DATA["a0-present-simple-he-she"]
PATCHES["a2-going-to"] = PATCHES["a0-going-to"]
PATCHES["a2-past-simple-questions"] = _pick(("The verb be", "Negatives", "Questions", "A quick way"), True)
PATCHES["comparatives-superlatives"] = PATCHES["a1-comparatives-superlatives"]  # A2 unit with the same topic


def apply_grammar_patches(db: Session) -> int:
    """Replace the rule blocks of the patched units. Returns the number of units changed."""
    changed = 0
    for slug, make in PATCHES.items():
        rules = make()
        for module in db.scalars(select(Module).where(Module.slug == slug)).all():
            lesson = next((l for l in module.lessons if l.slug in ("rule", "grammar-explanation")), None)
            if lesson is None:
                continue
            blocks = sorted(lesson.content_blocks, key=lambda b: b.order_index)
            current = [(b.heading, b.body_en, b.body_mn) for b in blocks if b.block_type == B.rule]
            if current == rules:
                continue
            others = [b for b in blocks if b.block_type != B.rule]
            for b in blocks:
                if b.block_type == B.rule:
                    lesson.content_blocks.remove(b)
            for i, (h, en, mn) in enumerate(rules):
                lesson.content_blocks.append(LessonContent(block_type=B.rule, order_index=i, heading=h, body_en=en, body_mn=mn))
            for j, b in enumerate(others):
                b.order_index = len(rules) + j
            changed += 1
    return changed
