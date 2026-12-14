"""Pre-A1 Beginner path: 12 units for absolute beginners (greetings and 'be' through plans with 'going to'). All own content.
Every unit has a rule, practice, a use-it lesson (writing and speaking), a reading lesson, a listening lesson and a unit check."""
from app.seed.units_a0_1 import ORDER_1
from app.seed.units_a0_2 import ORDER_2
from app.seed.units_a0_3 import ORDER_3

_ALL = [*ORDER_1, *ORDER_2, *ORDER_3]
ORDER = [u["slug"] for u in _ALL]
UNITS = {u["slug"]: u for u in _ALL}
