# tests/test_evaluator_contract.py
from evaluator import batch_evaluate, write_eval_result
import tempfile
import os

sample_probs = [
    {"id":"t01","question":"q1","answer":"ans1","knowledge":"test","difficulty":1},
    {"id":"t02","question":"q2","answer":"ans2","knowledge":"test","difficulty":2}
]

def test_batch_evaluate_contract():
    ans_list = ["ans1","wrong"]
    recs = batch_evaluate(sample_probs, ans_list)
    assert len(recs) ==2
    for r in recs:
        assert "id" in r
        assert "question" in r
        assert "user_ans" in r
        assert "std_ans" in r
        assert "correct" in r
        assert isinstance(r["correct"], bool)

def test_write_eval_result_file():
    recs = batch_evaluate(sample_probs, ["ans1","ans2"])
    with tempfile.NamedTemporaryFile(mode="w+",encoding="utf‑8",delete=False) as fp:
        tmp_path = fp.name
    try:
        write_eval_result(recs, tmp_path)
        with open(tmp_path,"r",encoding="utf‑8") as f:
            content = f.read()
        assert len(content) > 0
    finally:
        os.unlink(tmp_path)
