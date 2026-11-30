# tests/test_problems.py
from problems import (
    get_all_problems,
    get_problem_by_id,
    get_problems_by_knowledge,
    get_problems_by_difficulty
)

REQUIRED_FIELDS = {"id", "question", "answer", "knowledge", "difficulty"}
DIFFICULTY_MIN = 1
DIFFICULTY_MAX = 4


def test_all_problems_mandatory_fields():
    """校验每道题目都拥有全部必填字段"""
    all_problems = get_all_problems()
    for p in all_problems:
        missing = REQUIRED_FIELDS - set(p.keys())
        assert len(missing) == 0, f"题目缺失字段: {missing}, id={p.get('id', 'UNKNOWN')}"


def test_field_content_not_empty():
    """校验 question answer knowledge 不为空字符串"""
    all_problems = get_all_problems()
    for p in all_problems:
        pid = p["id"]
        assert isinstance(p["question"], str) and len(p["question"].strip()) > 0, f"id={pid} 题干为空"
        assert isinstance(p["answer"], str) and len(p["answer"].strip()) > 0, f"id={pid} 答案为空"
        assert isinstance(p["knowledge"], str) and len(p["knowledge"].strip()) > 0, f"id={pid} 知识点为空"


def test_difficulty_valid():
    """难度必须是整数 1~4"""
    all_problems = get_all_problems()
    for p in all_problems:
        d = p["difficulty"]
        pid = p["id"]
        assert isinstance(d, int), f"id={pid}, 难度不是整数, value={d}"
        assert DIFFICULTY_MIN <= d <= DIFFICULTY_MAX, f"id={pid}, 难度越界 d={d}, 允许1‑4"


def test_id_uniq():
    """所有题目id不可重复"""
    all_problems = get_all_problems()
    id_list = [p["id"] for p in all_problems]
    assert len(id_list) == len(set(id_list)), "存在重复题目ID，题库数据错误"


def test_get_problem_by_id_work():
    """测试按id查询函数"""
    all_problems = get_all_problems()
    if len(all_problems) > 0:
        sample = all_problems[0]
        found = get_problem_by_id(sample["id"])
        assert found is not None
        assert found["id"] == sample["id"]
    # 查询不存在id返回None
    assert get_problem_by_id("non_exist_99999") is None


def test_get_by_knowledge_return_list():
    """按知识点筛选返回list类型"""
    res = get_problems_by_knowledge("因式分解")
    assert isinstance(res, list)


def test_get_by_difficulty_return_correct():
    """按难度筛选，返回题目难度匹配"""
    target_level = 3
    res = get_problems_by_difficulty(target_level)
    assert isinstance(res, list)
    for item in res:
        assert item["difficulty"] == target_level
