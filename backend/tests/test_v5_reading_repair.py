import copy
import json
from types import SimpleNamespace
import unittest
from pathlib import Path
from app.seed.v5_apply import records, repair_exercise

class TestV5ReadingRepair(unittest.TestCase):
    def test_manifest_counts_and_unique_statements(self):
        entries = records()
        self.assertEqual(len(entries), 22)
        self.assertEqual(sum(len(r["questions"]) for r in entries), 58)
        for r in entries:
            self.assertEqual(len(r["passage"].split("\n\n")), 2)
            self.assertEqual(len({q["order"] for q in r["questions"]}), len(r["questions"]))

    def test_idempotence_and_preservation(self):
        for r in records():
            questions = []
            for spec in r["questions"]:
                options = [{"key":spec["key"], "text":spec.get("option_fix", {}).get("old", "answer")}]
                questions.append(SimpleNamespace(id=spec["order"], order_index=spec["order"], prompt=spec["old"],
                    correct_answer={"key":spec["key"]}, options=options, explanation_en=None, prompt_mn=None,
                    explanation_mn=None, points=1))
            ex = SimpleNamespace(id="original", skill="reading", audio_transcript=None, audio_url=None,
                passage=r["original"], questions=questions)
            keys = [q.correct_answer.copy() for q in questions]
            self.assertEqual(repair_exercise(ex,r), (1,len(questions)))
            self.assertEqual(repair_exercise(ex,r), (0,0))
            self.assertEqual([q.correct_answer for q in questions],keys)
            self.assertEqual([q.id for q in questions],[q["order"] for q in r["questions"]])
            ex.audio_transcript = "locked"
            with self.assertRaises(ValueError):
                repair_exercise(ex,r)
            ex.audio_transcript = None
            ex.passage = "unexpected content"
            with self.assertRaises(ValueError):
                repair_exercise(ex,r)

if __name__ == "__main__":
    unittest.main()
