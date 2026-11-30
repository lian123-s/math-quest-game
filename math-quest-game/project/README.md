
## 5. math‑quest‑game/project/README.md
```markdown
# project/ 速查
- `initial_program.py`：核心，`decide()` 主流水线，EVOLVE可演化块，实现闯关Agent决策逻辑
- `evaluator.py`：冻结考官，批量仿真会话，计算评分，输出病历报告
- `problems.py`：城邦题库加载、题目生成
- `solve.py`：demo入口；启动一局完整闯关会话，输出完整报告
- `audit_ranking.py`：审计难度错配率、关卡顺序合理性
- `config.yaml`：OpenEvolve演化配置
- `eval_v3_result.txt`：v3版本评估原始日志
- `eval_v2_baseline.txt`：旧基线版本日志

tests/：合约单元测试，保证模块输入输出契约稳定。