
## 2. math‑quest‑game/SKILL.md
```markdown
---
title: math‑quest‑game 数学城邦闯关Agent
version: v3.1
author: 【刘倩，10241510058】【孟天佑，10241510063】
knowledge_boundary: "限定初中数学白名单知识点"
task: "接收学生画像，生成自适应城邦数学闯关会话，出题，调节难度，引导思考，输出学情报告，禁止直接输出完整答案"
constraints:
  - 只能使用白名单内数学知识点，越界题目得0分并降级
  - Agent仅做会话调度，不能直接给出完整题目的标准答案
  - 输出必须附带关卡选择依据、缺陷风险清单
input_schema:
  student_profile: 学生水平标签
  target_city_state: 指定目标城邦
  history_records: 历史答题会话记录
output_schema: "Top‑N闯关方案，包含城邦关卡、难度档位、提示策略、学情诊断报告、风险缺陷清单"
---

# Workflow
1. extract_features：提取学生、关卡、会话特征
2. generate_combos：生成【城邦‑关卡‑难度】候选配方
3. grade_combos：可行性、知识点合规评级，生成缺陷清单
4. arbitrate：仿真会话仲裁；难度严重不匹配直接降级
5. build_book：构建Top‑N闯关决策报告
6. build_claims：学情预测校准，对比基线出题策略

边界：只对白名单知识点做自适应闯关；模型幻觉属于底层模型固有风险，Agent无法消除。
