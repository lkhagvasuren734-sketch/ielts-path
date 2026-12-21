from app.services import casting, eleven, tts

ROSTER = [
    {"id": "f-young-uk", "name": "A", "g": "f", "accent": "en-GB", "child": False, "age": "young", "use": "conversational"},
    {"id": "f-mid-uk-news", "name": "B", "g": "f", "accent": "en-GB", "child": False, "age": "adult", "use": "informative_educational"},
    {"id": "m-mid-uk-news", "name": "C", "g": "m", "accent": "en-GB", "child": False, "age": "adult", "use": "narration"},
    {"id": "m-old-uk", "name": "D", "g": "m", "accent": "en-GB", "child": False, "age": "senior", "use": "conversational"},
    {"id": "m-kid", "name": "E", "g": "m", "accent": "en-GB", "child": True, "age": "child", "use": "characters"},
    {"id": "m-young-uk", "name": "F", "g": "m", "accent": "en-GB", "child": False, "age": "young", "use": "conversational"},
]


def test_one_person_keeps_one_label_and_sentence_openers_are_not_speakers():
    turns = tts.parse_script("Host: Welcome. Professor Chen: Thanks. Host: So? Chen: Well. One last thing: the data matter. Chen: Indeed.")
    assert [s for s, _ in turns] == ["Host", "Professor Chen", "Host", "Professor Chen", "Professor Chen"]
    assert "One last thing: the data matter." in turns[3][1]  # stays inside Chen's turn, not a new voice


def test_gender_age_situation_from_the_label():
    assert casting.gender("Eva") == "f" and casting.gender("Mr Banerjee") == "m" and casting.gender("Mrs Clark") == "f" and casting.gender("Chair") is None
    assert casting.age("Boy") == "child" and casting.age("Student") == "young" and casting.age("Grandad") == "senior" and casting.age("Host") == "adult"
    assert casting.formal("Radio presenter") and casting.formal("Dr Hale") and not casting.formal("Friend")


def test_cast_matches_age_gender_and_situation_and_never_repeats_a_voice():
    who = {"Presenter": {"g": "m", "age": "adult", "formal": True}, "Grandad": {"g": "m", "age": "senior", "formal": False},
           "Boy": {"g": "m", "age": "child", "formal": False}, "Student": {"g": "m", "age": "young", "formal": False},
           "Eva": {"g": "f", "age": "young", "formal": False}}
    got = eleven.cast(who, {}, "k", ROSTER)
    assert got == {"Presenter": "m-mid-uk-news", "Grandad": "m-old-uk", "Boy": "m-kid", "Student": "m-young-uk", "Eva": "f-young-uk"}
