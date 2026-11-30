# solve.py
def check_answer(user_input: str, std_answer: str) -> tuple[bool, str]:
    """
    基础判题函数，字符串完全匹配，去除首尾空白
    :param user_input: 用户输入答案字符串
    :param std_answer: 题库标准答案字符串
    :return: (is_correct:bool, message:str)
    """
    user = user_input.strip()
    std = std_answer.strip()
    if user == std:
        return True, "✅回答正确！"
    else:
        tip = f"❌回答错误，参考答案：{std}"
        return False, tip