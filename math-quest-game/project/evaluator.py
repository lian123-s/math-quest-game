# evaluator.py
from solve import check_answer
from typing import List, Dict
import yaml

def batch_evaluate(problem_list: List[Dict], simulate_answers: List[str]) -> List[Dict]:
    """
    批量评估一批题目，输入题目列表 + 模拟作答答案列表
    返回每条评估记录：id、question、user_ans、std_ans、correct
    """
    records = []
    for prob, sim_ans in zip(problem_list, simulate_answers):
        ok, _msg = check_answer(sim_ans, prob["answer"])
        rec = {
            "id": prob["id"],
            "question": prob["question"],
            "user_ans": sim_ans,
            "std_ans": prob["answer"],
            "correct": ok
        }
        records.append(rec)
    return records


def write_eval_result(records: List[Dict], out_file: str):
    """将评估记录写入文本文件"""
    lines = []
    for item in records:
        line = (
            f"id:{item['id']} | correct:{item['correct']}\n"
            f"Q:{item['question']}\n"
            f"user:{item['user_ans']}\n"
            f"std:{item['std_ans']}\n"
            "-----\n"
        )
        lines.append(line)
    with open(out_file, "w", encoding="utf-8") as f:
        f.writelines(lines)


def run_evaluation(problem_list: List[Dict], simulate_answers: List[str], output_path: str):
    """执行完整评估，写入文件"""
    recs = batch_evaluate(problem_list, simulate_answers)
    write_eval_result(recs, output_path)
    return recs
