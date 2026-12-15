"""Question helpers and two reading passages for the IELTS practice sets (all text written for this platform, not taken from any published test book)."""

TFNG = [{"key": "true", "text": "True"}, {"key": "false", "text": "False"}, {"key": "not given", "text": "Not Given"}]
YNNG = [{"key": "yes", "text": "Yes"}, {"key": "no", "text": "No"}, {"key": "not given", "text": "Not Given"}]


def gap(n, prompt, accepted, ex="", ex_mn=""):
    return {"n": n, "type": "gap_fill", "prompt": prompt, "answer": {"accepted": accepted}, "explanation": ex, "explanation_mn": ex_mn}


def short(n, prompt, accepted, ex="", ex_mn=""):
    return {"n": n, "type": "short", "prompt": prompt, "answer": {"accepted": accepted}, "explanation": ex, "explanation_mn": ex_mn}


def mcq(n, prompt, options, key, ex="", ex_mn=""):
    return {"n": n, "type": "mcq", "prompt": prompt, "options": [{"key": k, "text": t} for k, t in options], "answer": {"key": key},
            "explanation": ex, "explanation_mn": ex_mn}


def tfng(n, prompt, key, ex="", ex_mn=""):
    return {"n": n, "type": "tfng", "prompt": prompt, "options": TFNG, "answer": {"key": key}, "explanation": ex, "explanation_mn": ex_mn}


def ynng(n, prompt, key, ex="", ex_mn=""):
    return {"n": n, "type": "ynng", "prompt": prompt, "options": YNNG, "answer": {"key": key}, "explanation": ex, "explanation_mn": ex_mn}


def abc(*texts):
    return [(k, t) for k, t in zip("ABC", texts)]


R1 = """The return of the beaver

A. For several hundred years beavers were absent from the rivers of Britain. Hunted for their fur and for a substance used in medicine, they were wiped out by the sixteenth century. In recent years, however, they have begun to return, first in carefully monitored trials and later in wild populations that appeared along some English rivers.

B. Beavers are often called "ecosystem engineers" because they change the landscape around them. By cutting down trees and building dams, they create ponds and wetlands. These areas store water during heavy rain, which can reduce the risk of flooding in towns further downstream. A study of one catchment found that the peak flow of water after storms fell by about thirty per cent once a family of beavers had settled there.

C. Wetlands made by beavers also support a great variety of wildlife. Frogs, dragonflies, birds and fish all use the shallow ponds, and researchers have recorded more species near beaver dams than along similar streams without them. Some fish, such as young trout, benefit from the cool, deep pools that the dams produce.

D. Not everyone welcomes the animals, however. Farmers report that beavers can flood fields and block drainage channels, and some landowners lose valuable trees. Conservation organisations argue that these problems can usually be solved with simple measures such as pipes that control the water level, and that compensation schemes should be offered where damage cannot be avoided.

E. The future of the species in Britain now depends largely on government policy. Supporters want beavers to be allowed to spread naturally, while opponents prefer that they remain in fenced areas. Whatever is decided, the experience so far shows that restoring a lost species is rarely simple, and that local communities need to be involved from the start."""

R2 = """Learning in a digital age

A. Ten years ago, a classroom without a computer would have seemed ordinary. Today many schools provide every pupil with a tablet, and teachers use online platforms to set homework and track progress. Supporters say this makes lessons more engaging and allows children to learn at their own pace.

B. Critics, however, point out that technology does not automatically improve results. A large international comparison found no clear link between the amount of computer use in school and students' scores in reading or mathematics. In some countries, pupils who used computers moderately did slightly better than those who never used them, but heavy users did worse.

C. One reason may be distraction. A tablet that can display a lesson can also display games and social media. Teachers describe spending a large part of each class simply making sure that pupils are looking at the right screen. Several schools have therefore introduced "device-free hours", and early reports suggest that concentration improves.

D. Another concern is the quality of what students read online. Surveys show that many teenagers find it hard to tell reliable information from advertising or opinion. Educators now argue that the ability to judge sources should be taught as carefully as spelling or grammar.

E. None of this means that technology has no place in the classroom. Used well, it gives pupils in remote areas access to expert teachers, helps students with disabilities, and lets teachers see at once which topics a class has not understood. The challenge for schools is to decide when a screen helps and when a book or a conversation works better."""


def multi(n, group, prompt, options, keys, ex="", ex_mn=""):
    """'Choose TWO letters': two consecutive question numbers share one prompt, one option list and one set of correct letters."""
    base = {"type": "multi", "group": group, "prompt": prompt, "options": [{"key": k, "text": t} for k, t in options],
            "answer": {"keys": list(keys)}, "explanation": ex, "explanation_mn": ex_mn}
    return [{**base, "n": n}, {**base, "n": n + 1}]
