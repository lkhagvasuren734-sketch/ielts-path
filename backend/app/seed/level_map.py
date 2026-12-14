"""The General English path: the order of units in each level. Each level ends with its level exam."""
from app.models.enums import CEFRLevel
from app.seed import units_a0, units_a1, units_a2, units_b1, units_b2, units_c

LEVELS = [
    (CEFRLevel.A0, "general-a0", units_a0.ORDER, units_a0.UNITS, []),
    (CEFRLevel.A1, "general-a1", units_a1.ORDER, units_a1.UNITS, []),
    (CEFRLevel.A2, "general-a2", units_a2.ORDER, units_a2.UNITS, []),
    (CEFRLevel.B1, "general-b1", units_b1.ORDER, units_b1.UNITS, []),
    (CEFRLevel.B2, "general-b2", units_b2.ORDER, units_b2.UNITS, []),
    (CEFRLevel.C1, "general-c1", units_c.ORDER_C1, units_c.UNITS_C1, []),
    (CEFRLevel.C2, "general-c2", units_c.ORDER_C2, units_c.UNITS_C2, []),
]
