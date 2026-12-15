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
