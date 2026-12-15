from sqlalchemy import text

from app.seed.run import simplify_low_level_tfng


def test_a0_a2_have_only_true_false(seeded, db):
    simplify_low_level_tfng(db)
    db.commit()
    rows = db.execute(text("""select c.slug, jsonb_array_length(q.options) from questions q join exercises e on e.id=q.exercise_id
        join lessons l on l.id=e.lesson_id join modules m on m.id=l.module_id join courses c on c.id=m.course_id
        where q.question_type='true_false_not_given'""")).all()
    assert rows
    for slug, n in rows:
        assert n == (2 if slug in ("general-a0", "general-a1", "general-a2") else 3), slug


def test_a0_a1_show_mongolian_words(seeded, db):
    simplify_low_level_tfng(db)
    db.commit()
    got = db.execute(text("""select c.slug, q.options->0->>'text' from questions q join exercises e on e.id=q.exercise_id
        join lessons l on l.id=e.lesson_id join modules m on m.id=l.module_id join courses c on c.id=m.course_id
        where q.question_type='true_false_not_given' and c.slug in ('general-a0','general-a1','general-a2')""")).all()
    assert {t for s, t in got if s != "general-a2"} == {"True (Үнэн)"} and {t for s, t in got if s == "general-a2"} == {"True"}


def test_lesson_titles_start_with_their_kind(seeded, db):
    from app.seed.run import normalize_lesson_titles
    normalize_lesson_titles(db)
    db.commit()
    rows = db.execute(text("select slug, title, title_mn from lessons where slug in ('rule','practice','use-it','unit-check','read-it','listen-it')")).all()
    kinds = {"rule": ("Grammar:", "Дүрэм:"), "practice": ("Practice:", "Дасгал:"), "use-it": ("Use it:", "Хэрэглээ:"),
             "unit-check": ("Unit check:", "Нэгжийн шалгалт:"), "read-it": ("Reading:", "Унших:"), "listen-it": ("Listening:", "Сонсох:")}
    assert rows
    for slug, en, mn in rows:
        assert en.startswith(kinds[slug][0]) and mn.startswith(kinds[slug][1]), (slug, en, mn)


def test_old_mongolian_names_are_renamed_in_stored_content(seeded, db):
    from app.seed.run import rename_names_in_database
    db.execute(text("""update questions set prompt = 'ZZ Who is Mrs Dolgor? Nomin and Temuulen. Nomins is not a name.', options = '[{"key":"a","text":"Nomin"}]'::jsonb
                        where id = (select id from questions limit 1)"""))
    db.execute(text("update exercises set audio_transcript = 'ZZ Teacher: I am Mrs Dolgor. Boy: I am Temuulen.' where id = (select id from exercises limit 1)"))
    db.commit()
    assert rename_names_in_database(db) >= 2
    db.commit()
    q = db.execute(text("select prompt, options::text from questions where prompt like 'ZZ Who is Mrs%'")).one()
    assert q[0] == "ZZ Who is Mrs Clark? Mary and Daniel. Nomins is not a name." and "Mary" in q[1] and "Nomin" not in q[1]
    assert db.execute(text("select audio_transcript from exercises where audio_transcript like 'ZZ Teacher: I am%'")).scalar() == "ZZ Teacher: I am Mrs Clark. Boy: I am Daniel."
    db.execute(text("update questions set prompt_mn = 'Ану хэнд хэлсэн бэ? Гэрэл унтарсан.' where prompt like 'ZZ Who is Mrs%'"))
    db.commit()
    rename_names_in_database(db)
    db.commit()
    assert db.execute(text("select prompt_mn from questions where prompt like 'ZZ Who is Mrs%'")).scalar() == 'Элла хэнд хэлсэн бэ? Гэрэл унтарсан.'
    assert rename_names_in_database(db) == 0


def test_vocabulary_lessons_do_not_repeat_the_vocabulary_word(seeded, db):
    from app.seed.run import normalize_lesson_titles
    normalize_lesson_titles(db)
    db.commit()
    rows = db.execute(text("select l.title, l.title_mn from lessons l join modules m on m.id = l.module_id where m.slug like 'vocab-%'")).all()
    assert rows
    for en, mn in rows:
        assert "Vocabulary" not in en and "Үгсийн сан" not in (mn or ""), (en, mn)
