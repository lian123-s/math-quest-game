# main.py
from initial_program import interactive_game
from evaluator import run_evaluation
from audit_ranking import parse_eval_file, calc_statistics, print_report
from problems import get_all_problems
import yaml

def load_config():
    with open("config.yaml","r",encoding="utf‑8") as f:
        return yaml.safe_load(f)

def main():
    cfg = load_config()
    print("====数学题库项目主入口====")
    print("1：启动交互式答题闯关")
    print("2：执行批量模拟评估（生成eval_v3_result.txt）")
    opt = input("请选择模式(1/2):").strip()
    if opt == "1":
        interactive_game()
    elif opt == "2":
        all_prob = get_all_problems()
        sample = all_prob[:cfg["eval_sample_size"]]
        sim_ans = [p["answer"] for p in sample]
        run_evaluation(sample, sim_ans, cfg["output_v3"])
        print(f"✅评估完成，输出文件：{cfg['output_v3']}")
        records = parse_eval_file(cfg["output_v3"])
        stat = calc_statistics(records, all_prob)
        print_report(stat)
    else:
        print("无效选择，退出")

if __name__ == "__main__":
    main()
