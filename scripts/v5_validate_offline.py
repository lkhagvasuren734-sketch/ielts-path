from pathlib import Path
import ast
import json
import sys
from types import SimpleNamespace as NS
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"backend"))
from app.seed.v5_apply import records, repair_block, repair_exercise, repair_ielts_question

def check():
    entries=records()
    assert len(entries)==22
    total=0
    for r in entries:
        questions=[]
        for q in r["questions"]:
            options=[{"key":q["key"], "text":q.get("option_fix",{}).get("old","answer")}]
            questions.append(NS(id=q["order"],order_index=q["order"],prompt=q["old"],prompt_mn=None,explanation_mn=None,
                                explanation_en=None,correct_answer={"key":q["key"]},options=options,points=1))
        ex=NS(skill="reading",audio_transcript=None,audio_url=None,passage=r["original"],questions=questions)
        assert repair_exercise(ex,r)==(1,len(questions))
        assert repair_exercise(ex,r)==(0,0)
        assert [q.correct_answer["key"] for q in questions]==[q["key"] for q in r["questions"]]
        ex.audio_url="protected"
        try: repair_exercise(ex,r)
        except ValueError: pass
        else: raise AssertionError("audio-bearing exercise was accepted")
        total+=len(questions)
    assert total==58
    specs=json.loads((ROOT/"backend/app/seed/v5_pilot_blocks.json").read_text())
    keys=[(s["course"],s["unit"],s["lesson"],s["heading"]) for s in specs]
    assert len(keys)==len(set(keys))
    counts=Counter()
    for s in specs:
        b=NS(transcript=None,media_url=None,body_en=s["old_en"],body_mn=s["old_mn"],data={"collapsed":True} if "note_en" in s else None)
        assert repair_block(b,s)==1
        assert repair_block(b,s)==0
        if "note_en" in s:
            assert b.data["collapsed"] is True and b.data["v5_review_en"]==s["note_en"]
            if s["lesson"].startswith("writing"):
                assert len(b.body_en.split()) >= (150 if s["lesson"].endswith("1") else 250)
        if s["heading"]=="Warm-up":
            counts[s["course"]]+=1
        b.transcript="protected"
        try: repair_block(b,s)
        except ValueError: pass
        else: raise AssertionError("media block was accepted")
    assert [counts["general-"+v] for v in ("a0","a1","a2","b1","b2","c1","c2")]==[24,38,34,35,45,34,28]
    assert len(set(s["en"] for s in specs if s["heading"]=="Warm-up"))==238
    q={"parts":[{"transcript":"original","voices":{"a":"original"},"questions":[{"n":1,"prompt":"Surname: Hargreaves — Name: Daniel ______","answer":{"accepted":["hargreaves"]}}]}]}
    fixed=repair_ielts_question(q)
    assert fixed != q
    fixed["parts"][0]["questions"][0]["prompt"]=q["parts"][0]["questions"][0]["prompt"]
    assert fixed==q
    # Extract only pure functions from feedback module, without SQLAlchemy installed.
    tree=ast.parse((ROOT/"backend/app/services/answer_feedback.py").read_text())
    names={"_tokens","_best","_completed","_comprehension_hint","_rank_practice"}
    nodes=[n for n in tree.body if (isinstance(n,ast.FunctionDef) and n.name in names) or
           (isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="STOP" for t in n.targets))]
    import re
    env={"re":re,"Question":NS}
    exec(compile(ast.Module(body=nodes,type_ignores=[]),"<feedback-functions>","exec"),env)
    assert env["_completed"](NS(prompt="Name: ______"),"Jo")=="Name: Jo"
    assert "does not establish" in env["_comprehension_hint"]("Not Given","reading")[0]
    q=NS(id="q",exercise_id="one",prompt="I ___ to work",question_type="gap_fill",grammar_tag="past")
    a=NS(id="a",exercise_id="one",prompt="I ___ at work",question_type="gap_fill",grammar_tag="past")
    b=NS(id="b",exercise_id="two",prompt="Do you work?",question_type="mcq",grammar_tag="present")
    c=NS(id="c",exercise_id="three",prompt="She ___ to town",question_type="mcq",grammar_tag="past")
    assert env["_rank_practice"]([a,b,c],q,{"work"}) is c
    assert env["_rank_practice"]([a,b],q,{"work"}) is None
    print(f"PASS: {len(entries)} audited passage repairs, {total} question repairs, {len(specs)} lesson blocks, {sum(counts.values())} distinct warm-ups, guarded idempotency, model answer notes, IELTS prompt-only change and feedback helpers.")

if __name__=="__main__":
    check()
