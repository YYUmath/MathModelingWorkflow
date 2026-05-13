# 四问顺序重构代码运行报告

脚本：`05_code/question_logic_solver.py`

## 1. 代码结构

| 函数 | 对应问题 | 作用 |
|---|---|---|
| `solve_q1` | 第 1 问 | 建立合规判定和多目标规划统一候选集 |
| `solve_q2` | 第 2 问 | 将多目标模型实例化到城市/长途和 SUV 容量区间 |
| `solve_q3` | 第 3 问 | 求技术减重容量增益、敏感性和鲁棒性 |
| `solve_q4` | 第 4 问 | 将模型结果映射到产业影响和政策建议 |

## 2. 输出表格

- `07_tables\question_logic_q1_designs.csv`
- `07_tables\question_logic_q1_representative.csv`
- `07_tables\question_logic_q1_q2_objectives.csv`
- `07_tables\question_logic_q2_capacity_intervals.csv`
- `07_tables\question_logic_q2_combined_designs.csv`
- `07_tables\question_logic_q2_best_by_xb.csv`
- `07_tables\question_logic_q2_pareto_xb60.csv`
- `07_tables\question_logic_q3_lightweight_gain.csv`
- `07_tables\question_logic_q3_sensitivity.csv`
- `07_tables\question_logic_q3_robustness_samples.csv`
- `07_tables\question_logic_q3_robustness_summary.csv`
- `07_tables\question_logic_q4_policy_evidence.csv`
- `07_tables\question_logic_q4_enterprise_strategy.csv`

## 3. 输出图像

- `06_figures\question_logic_q1_compliance_ecl.png`
- `06_figures\question_logic_q2_capacity_bounds.png`
- `06_figures\question_logic_q1_q2_pareto.png`
- `06_figures\question_logic_q3_lightweight_gain.png`
- `06_figures\question_logic_q3_sensitivity_tornado.png`
- `06_figures\question_logic_q3_robustness_capacity.png`
- `06_figures\question_logic_q4_evidence_chain.png`

## 4. 关键结果

- 第 1 问：合规判定和多目标规划不再只属于第 2 问，而是在 `solve_q1` 中先建立统一候选集和目标指标。
- 第 2 问：中型 SUV 城市/长途容量区间和最低成本候选由同一多目标候选集筛选得到。
- 第 3 问：轻量化容量增益、敏感性和鲁棒性均由第 2 问求解器重复调用得到。
- 第 4 问：产业影响和政策建议只引用前 3 问输出，不新增未经计算的结论。
