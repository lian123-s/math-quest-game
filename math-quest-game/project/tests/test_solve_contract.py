# tests/test_solve_contract.py
from solve import check_answer

def test_solve_contract_return_type():
    """合约测试：校验返回值类型 (bool, str)"""
    res = check_answer("x=5","x=5")
    assert isinstance(res, tuple)
    assert len(res) == 2
    assert isinstance(res[0], bool)
    assert isinstance(res[1], str)

def test_solve_correct_case():
    ok,msg = check_answer("x=3","x=3")
    assert ok is True
    assert "✅" in msg

def test_solve_wrong_case():
    ok,msg = check_answer("x=1","x=3")
    assert ok is False
    assert "❌" in msg

def test_solve_strip_blank():
    ok,_ = check_answer("  x=2  ","x=2")
    assert ok is True
