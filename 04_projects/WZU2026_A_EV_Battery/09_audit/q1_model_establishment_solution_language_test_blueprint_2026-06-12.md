# Section Writing Blueprint

## Metadata

- Contest: 2026 年温州大学数学建模竞赛
- Problem: 新能源汽车电池容量优化与政策适配研究
- Question: 问题一
- Section: 模型建立与求解
- Active contest profile: Chinese mathematical-modeling competition
- Source model/result files: `05_code/q1_clean_solver.py`; `09_audit/q1_clean_run_report.md`; `07_tables/q1_clean_recommendations.csv`
- Draft status: drafted

## Section Job And Reader Question

- Section job: 建立可复现的政策合规判定模型，并说明候选容量方案如何由法规边界、工程评价和场景需求共同筛选。
- Reader question: 一个电池容量方案为何合规、如何进入候选集、代表方案又如何从多目标权衡中产生？
- Controlling claim: 强制法规合规是硬门槛，综合合规裕度和 Pareto 筛选只用于比较已合规方案。
- Required input from previous section or question: 题面参数、GB 36980.1--2025 电耗限值关系、情景参数边界。
- Output passed to the next section or question: 政策合规候选集、分场景 Pareto 集、代表性容量方案及模型边界。

## Strategy Retrieval

| Strategy | Source cases | Maturity | Why applicable | Unsuitable-condition check | Localization decision |
|---|---|---|---|---|---|
| 决策依据和指标定义先于策略结果 | CUMCM 2024 B 等官方案例 | cross_case_supported | 本问必须先区分法规硬门槛与综合评价 | 不把指标权重写成法规要求 | 采用 |
| 求解算法写成计算障碍、算法动作、停止或筛选规则、输出用途 | 多个官方案例 | candidate | 低维混合变量适合显式枚举和 Pareto 筛选 | 不宣称枚举规则适用于高维问题 | 采用 |
| 结果后紧接比较、解释和边界 | 多个官方案例 | cross_case_supported | 推荐容量需要解释场景差异和参数边界 | 不用解释替代证据 | 采用 |

## Paragraph Role Plan

| Paragraph | Role | Controlling Claim | Evidence | Transition |
|---|---|---|---|---|
| P1 | 建模总览 | 强制合规与综合评价必须分层 | 题目要求与代码结构 | 进入变量与耦合链 |
| P2-P4 | 建立法规与耦合模型 | 容量由能量密度和质量派生，并通过整备质量影响电耗合规 | 核心公式 | 进入综合评价 |
| P5-P6 | 建立综合指标和场景模型 | H 只比较已合规方案，场景需求形成不同可行域 | 指标和场景公式 | 进入汇总模型 |
| P7 | 汇总优化模型 | 目标与硬约束边界明确 | max/min + s.t. | 进入求解 |
| P8-P9 | 求解算法 | 低维变量可显式枚举，Pareto 保留真实权衡 | 网格与筛选规则 | 进入结果 |
| P10-P11 | 结果解释 | 长途需求抬高容量，推荐值是情景下代表方案 | 运行报告与表格 | 交付后续问题 |

## Evidence And Figure Table Plan

| Claim | Evidence | Figure or table | Insertion point | Written interpretation | Boundary |
|---|---|---|---|---|---|
| 候选集满足强制电耗合规 | `q1_clean_policy_candidates.csv` | 可选表 | 求解结果 | 合规是硬筛选，不是加权得分 | 普通车型主情景 |
| 两场景形成不同可行域 | `q1_clean_run_report.md` | 结果表 | 结果段 | 长途需求显著缩小可行集 | 场景修正系数为情景设定 |
| 三目标存在权衡 | `q1_clean_pareto_city.csv`; `q1_clean_pareto_long.csv` | `q1_clean_fig2_scenario_pareto` | 结果段后 | 推荐方案不是三个目标分别最优 | 代表评分含主观权重 |

## Transition And Boundary Plan

- Previous section link: 从问题分析中的容量增益与质量、电耗、成本矛盾进入数学表达。
- Internal transition risks: 避免把综合合规裕度写成法规条款；避免把场景参数写成题面事实。
- Next section link: 将政策合规候选集和代表方案交给问题二进行具体车型容量区间分析。
- Claims that must be weakened if evidence is missing: 全局最优、真实车型适用性、单项轻量化技术效果。
- Conclusion boundary: 推荐容量仅在当前网格、基准车和情景参数下成立。

## Reverse Outline And Review

| Paragraph | Actual message after drafting | Matches planned role? | Evidence complete? | Transition works? | Revision |
|---|---|---|---|---|---|
| P1-P11 | 强制合规 -> 耦合关系 -> 综合评价 -> 汇总模型 -> 枚举与 Pareto -> 结果及边界 | yes | yes | yes | 待人工语言评审 |
