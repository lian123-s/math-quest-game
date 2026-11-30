# audit_ranking.py
from typing import List, Dict
import re

def parse_eval_file(file_path: str) -> List[Dict]:
    """解析评估输出txt文件，读取每条记录"""
    records = []
    with open(file_path, "r", encoding="utf‑8") as f:
        text = f.read()
    blocks = text.split("-----\n")
    for blk in blocks:
        blk = blk.strip()
        if not blk:
            continue
        lines = blk.splitlines()
        rid = None
        correct = None
        for ln in lines:
            if ln.startswith("id:"):
                rid = ln.split("|")[0].replace("id:", "").strip()
            if ln.startswith("correct:"):
                correct = "True" in ln
        if rid is not None and correct is not None:
            records.append({"id": rid, "correct": correct})
    return records


def calc_statistics(records: List[Dict], all_problems: List[Dict]) -> Dict:
    """
    整体统计 + 按知识点统计正确率，找出薄弱知识点
    """
    total = len(records)
    right = sum(1 for r in records if r["correct"])
    total_acc = right / total if total > 0 else 0

    # id -> problem映射
    id2prob = {p["id"]: p for p in all_problems}
    knowledge_stats = {}

    for rec in records:
        pid = rec["id"]
        if pid not in id2prob:
            continue
        know = id2prob[pid]["knowledge"]
        if know not in knowledge_stats:
            knowledge_stats[know] = {"total": 0, "ok":0}
        knowledge_stats[know]["total"] += 1
        if rec["correct"]:
            knowledge_stats[know]["ok"] +=1

    knowledge_result = []
    weak_points = []
    for k, stat in knowledge_stats.items():
        acc = stat["ok"] / stat["total"] if stat["total"]>0 else 0
        knowledge_result.append({"knowledge":k,"acc":acc,"count":stat["total"]})
        if acc < 0.60 and stat["total"] >=2:
            weak_points.append(k)

    return {
        "total_count": total,
        "correct_count": right,
        "total_accuracy": total_acc,
        "knowledge_stat": knowledge_result,
        "weak_knowledge_points": weak_points
    }


def print_report(stat_result: Dict):
    """控制台打印统计报告"""
    print("="*50)
    print(f"总题数:{stat_result['total_count']}  答对:{stat_result['correct_count']}")
    print(f"整体正确率: {stat_result['total_accuracy']:.2%}")
    print("-"*40)
    print("各知识点正确率：")
    for item in stat_result["knowledge_stat"]:
        print(f"【{item['knowledge']}】 正确率 {item['acc']:.2%} 题量 {item['count']}")
    print("-"*40)
    if stat_result["weak_knowledge_points"]:
        print("⚠️诊断薄弱知识点：")
        for wp in stat_result["weak_knowledge_points"]:
            print(f"  - {wp}")
    else:
        print("✅未检测到明显薄弱知识点")
    print("="*50)
