"""All IELTS practice sets: 10 sets x (listening, reading, writing, speaking), each with two timed parts."""
from app.seed import ielts_sets_1_2, ielts_sets_3_4, ielts_sets_5_6, ielts_sets_7_8, ielts_sets_9_10

TESTS = [t for m in (ielts_sets_1_2, ielts_sets_3_4, ielts_sets_5_6, ielts_sets_7_8, ielts_sets_9_10) for t in m.TESTS]
