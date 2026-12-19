"""Vocabulary with SM-2 spaced repetition."""
from datetime import timedelta

from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.core.errors import not_found
from app.models import StudentVocabulary, User, Vocabulary
from app.models.enums import CEFR_ORDER, VocabStatus
from app.services.access import utcnow
from app.services.activity import record_activity
from app.services import word_images

NEW_PER_DAY = 8


def _level_set(user: User) -> list[str]:
    p = user.profile
    level = (p.current_level or p.self_reported_level) if p else None
    idx = CEFR_ORDER.index(level.value if hasattr(level, "value") else level) if level else 0
    return CEFR_ORDER[max(0, idx - 1): idx + 2]  # one level below to one above


def daily_set(db: Session, user: User) -> dict:
    now = utcnow()
    due = db.scalars(select(StudentVocabulary).options(selectinload(StudentVocabulary.vocabulary))
                     .where(StudentVocabulary.user_id == user.id, StudentVocabulary.due_at <= now,
                            StudentVocabulary.status != VocabStatus.mastered)
                     .order_by(StudentVocabulary.due_at).limit(30)).all()
    started_today = db.scalar(select(func.count()).select_from(StudentVocabulary).where(
        StudentVocabulary.user_id == user.id, StudentVocabulary.created_at >= now - timedelta(hours=24))) or 0
    new_words: list[Vocabulary] = []
    if started_today < NEW_PER_DAY:
        known = select(StudentVocabulary.vocabulary_id).where(StudentVocabulary.user_id == user.id)
        new_words = db.scalars(select(Vocabulary).where(Vocabulary.cefr_level.in_(_level_set(user)), Vocabulary.id.not_in(known))
                               .order_by(Vocabulary.cefr_level, Vocabulary.topic.nulls_first(), Vocabulary.word).limit(NEW_PER_DAY - started_today)).all()
    imgs = word_images.with_images(db, [sv.vocabulary for sv in due] + new_words)
    return {"due": [_card(sv.vocabulary, sv, imgs) for sv in due], "new": [_card(v, None, imgs) for v in new_words]}


def _lesson_link(v: Vocabulary) -> dict:
    """The lesson that teaches this word's theme, when the word belongs to a vocabulary module."""
    m = v.module
    if m is None or not m.lessons:
        return {"lesson_id": None, "lesson_title": None, "lesson_title_mn": None}
    first = min(m.lessons, key=lambda l: l.order_index)
    return {"lesson_id": first.id, "lesson_title": m.title, "lesson_title_mn": m.title_mn}


def _card(v: Vocabulary, sv: StudentVocabulary | None, imgs: dict | None = None) -> dict:
    return {**_lesson_link(v), "has_image": bool(imgs and imgs.get(v.id)),
        "id": v.id, "word": v.word, "part_of_speech": v.part_of_speech, "cefr_level": v.cefr_level,
        "definition_en": v.definition_en, "definition_mn": v.definition_mn, "example_sentence": v.example_sentence,
        "pronunciation_ipa": v.pronunciation_ipa, "audio_url": v.audio_url, "topic": v.topic, "is_academic": v.is_academic,
        "status": sv.status if sv else "new", "due_at": sv.due_at if sv else None,
        "repetitions": sv.repetitions if sv else 0,
    }


def review(db: Session, user: User, vocabulary_id, quality: int) -> dict:
    """quality: 0 = forgot, 3 = hard, 4 = good, 5 = easy (SM-2)."""
    v = db.get(Vocabulary, vocabulary_id)
    if v is None:
        raise not_found("Word")
    sv = db.scalar(select(StudentVocabulary).where(StudentVocabulary.user_id == user.id,
                                                   StudentVocabulary.vocabulary_id == v.id).with_for_update())
    now = utcnow()
    if sv is None:
        sv = StudentVocabulary(user_id=user.id, vocabulary_id=v.id, ease_factor=2.5, interval_days=0, repetitions=0,
                               correct_count=0, incorrect_count=0, status=VocabStatus.learning)
        db.add(sv)
    if quality < 3:
        sv.repetitions = 0
        sv.interval_days = 0
        sv.incorrect_count += 1
        sv.due_at = now + timedelta(minutes=10)
        sv.status = VocabStatus.learning
    else:
        sv.correct_count += 1
        sv.repetitions += 1
        sv.interval_days = 1 if sv.repetitions == 1 else 3 if sv.repetitions == 2 else round(sv.interval_days * sv.ease_factor)
        sv.due_at = now + timedelta(days=sv.interval_days)
        sv.status = VocabStatus.mastered if sv.interval_days >= 21 else VocabStatus.review
    sv.ease_factor = max(1.3, sv.ease_factor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)))
    sv.last_reviewed_at = now
    record_activity(db, user, words_reviewed=1)
    db.commit()
    return _card(v, sv)


def word_list(db: Session, user: User, status: str | None = None) -> list[dict]:
    q = select(StudentVocabulary).options(selectinload(StudentVocabulary.vocabulary)).where(StudentVocabulary.user_id == user.id)
    if status:
        q = q.where(StudentVocabulary.status == status)
    rows = list(db.scalars(q.order_by(StudentVocabulary.due_at)))
    imgs = word_images.with_images(db, [sv.vocabulary for sv in rows])
    return [_card(sv.vocabulary, sv, imgs) for sv in rows]
