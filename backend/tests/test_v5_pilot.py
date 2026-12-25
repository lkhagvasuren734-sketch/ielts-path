from copy import deepcopy
from types import SimpleNamespace
import unittest
from app.seed.v5_apply import repair_block, repair_ielts_question

class TestV5Pilot(unittest.TestCase):
    def test_text_update_and_audio_rejection(self):
        a = SimpleNamespace(body_en="old",body_mn="old-mn",transcript=None,media_url=None)
        spec = dict(old_en="old",old_mn="old-mn",en="new",mn="new-mn",unit="test",heading="Warm-up")
        self.assertEqual(repair_block(a,spec),1)
        self.assertEqual(repair_block(a,spec),0)
        a.transcript="locked"
        with self.assertRaises(ValueError):
            repair_block(a,spec)

    def test_ielts_prompt_only(self):
        source={"parts":[{"transcript":"exact original audio script","voices":{"a":"voice"}, "questions":[{"n":1,"answer":{"accepted":["hargreaves"]},"prompt":"Surname: Hargreaves — Name: Daniel ______"}]}]}
        original=deepcopy(source)
        result=repair_ielts_question(source)
        self.assertEqual(source,original)
        result["parts"][0]["questions"][0]["prompt"]=original["parts"][0]["questions"][0]["prompt"]
        self.assertEqual(result,original)
