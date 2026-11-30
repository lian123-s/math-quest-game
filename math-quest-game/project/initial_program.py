# initial_program.py
from problems import get_problems_by_difficulty, get_problems_by_knowledge
from solve import check_answer

def interactive_game():
    wrong_list = []
    total_count = 0
    correct_count = 0
    while True:
        print("\n==========交互式数学答题系统==========")
        print("1. 按难度刷题")
        print("2. 按知识点关键词刷题")
        print("3. 查看错题本")
        print("4. 做题统计")
        print("5. 退出程序")
        choice = input("请输入功能序号(1‑5)：").strip()

        if choice == "1":
            try:
                lv = int(input("请输入难度(1‑4)：").strip())
            except ValueError:
                print("⚠️请输入数字！")
                continue
            if not 1 <= lv <=4:
                print("⚠️难度只能输入1~4")
                continue
            q_list = get_problems_by_difficulty(lv)
            if len(q_list) == 0:
                print("该难度暂无题目！")
                continue
            for q in q_list:
                print(f"\n【题目】{q['question']}")
                user_input = input("请写下你的答案：")
                ok, tip = check_answer(user_input, q["answer"])
                print(tip)
                total_count += 1
                if ok:
                    correct_count += 1
                else:
                    wrong_list.append(q)
                go_on = input("按回车继续下一题，输入q退出刷题：").strip()
                if go_on.lower() == "q":
                    break

        elif choice == "2":
            keyword = input("输入要刷题的知识点关键词：").strip()
            q_list = get_problems_by_knowledge(keyword)
            if len(q_list) ==0:
                print(f"没有找到知识点包含「{keyword}」的题目")
                continue
            for q in q_list:
                print(f"\n【题目】{q['question']}")
                user_input = input("请写下你的答案：")
                ok, tip = check_answer(user_input, q["answer"])
                print(tip)
                total_count += 1
                if ok:
                    correct_count +=1
                else:
                    wrong_list.append(q)
                go_on = input("按回车继续下一题，输入q退出刷题：").strip()
                if go_on.lower() == "q":
                    break

        elif choice == "3":
            print("\n--------错题本--------")
            if len(wrong_list) == 0:
                print("🎉本次还没有做错的题目！")
                continue
            for idx,q in enumerate(wrong_list, start=1):
                print(f"{idx}.【题干】{q['question']}")
                print(f"    标准答案：{q['answer']}\n")

        elif choice == "4":
            print("\n--------做题统计--------")
            print(f"总答题数：{total_count}")
            print(f"答对：{correct_count}")
            if total_count>0:
                rate = correct_count / total_count
                print(f"正确率：{rate:.1%}")
            else:
                print("正确率：暂无答题记录")

        elif choice == "5":
            print("👋程序结束，再见！")
            break
        else:
            print("⚠️无效输入，请输入1‑5数字！")


if __name__ == "__main__":
    interactive_game()
