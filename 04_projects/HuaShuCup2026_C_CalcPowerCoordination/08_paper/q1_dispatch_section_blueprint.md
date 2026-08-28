# 问题一基础调度小节：写作蓝图

## Metadata

- Contest: 2026年第七届华数杯数学建模竞赛
- Problem: C题
- Question: 问题一（基础算力调度子模块）
- Section: 延迟敏感型基础调度模型与结果分析
- Active contest profile: 华数杯官方模板；见`08_paper/template_selection_note.md`
- Source model/result files: `02_model_design/question1_model_design.md`、`09_audit/q1_formal_execution_report.md`、`07_tables/q1_formal/`
- Draft status: drafted，待人工审查

## Section Job And Reader Question

- Section job: 将附件一服务规则转为可行调度模型，说明全量算法与结论边界。
- Reader question: 不同敏感度任务如何被区别处理，且如何同时满足容量、功率、时延、期限与末端边界？
- Controlling claim: High到达即开工，Medium优先早开工，Low在截止窗口内填谷；该规则在五万任务上通过全部原单位硬约束审计。
- Required input from previous section or question: 官方实际任务、区域GPU/功率参数、非AI负荷、时延表和任务功率映射。
- Output passed to the next section or question: 执行区、起止时刻、区域小时资源台账、甘特图和GPU利用率；为后续问题提供任务侧基线。

## Strategy Retrieval

| Strategy | Source cases | Maturity | Why applicable | Unsuitable-condition check | Localization decision |
|---|---|---|---|---|---|
| 优化模型“变量—约束—目标—模型分析—算法”推进 | `competition_paper_structure_and_paragraph_moves.md` | 项目写作规范 | 调度问题必须先解释约束和服务规则 | 不以公式堆砌替代算法边界说明 | 小规模词典序模型验证，全量采用同优先级列表调度 |

## Paragraph Role Plan

| Paragraph | Role | Controlling Claim | Evidence | Transition |
|---|---|---|---|---|
| P1 | 规则转化 | High/Medium/Low决定不同开工逻辑 | 附件一约束契约 | 定义候选集合 |
| P2 | 数学模型 | 唯一性、GPU、IT、设施功率、SLA与期限统一约束 | 完整0--1模型 | 解释全量规模 |
| P3 | 求解 | 小样本精确对照；全量采用确定性列表调度 | 算法流程和小规模对照 | 导出全量结果 |
| P4 | 结果 | 服务质量、利用率和末端结清共同证明可行性 | 结果表、甘特图、热力图 | 给出结论边界 |

## Evidence And Figure Table Plan

| Claim | Evidence | Figure or table | Insertion point | Written interpretation | Boundary |
|---|---|---|---|---|---|
| 服务敏感度被区别处理 | High/Medium/Low等待及迁移率 | `q1_formal_sensitivity_summary.csv` | 调度结果开头 | Low承担有限填谷等待 | 不把Low等待等同违约 |
| 最终24小时方案可行 | 连续占用、继承状态和区域余量 | 甘特图、GPU热力图 | 服务质量表后 | 所有任务保持连续且无GPU超限 | 完整TaskID在支撑CSV中 |
| 硬约束全部满足 | 17项约束审计 | `q1_formal_constraint_audit.csv` | 调度结果结尾 | 原单位复核均通过 | 证明可行，不证明全局最优 |

## Transition And Boundary Plan

- Previous section link: 预测段只给出需求评估，调度段使用实际任务。
- Internal transition risks: 不得遗漏2376继承任务或2400--2405末端结清，也不得将能源目标混入问题一。
- Next section link: 输出可作为后续问题的任务侧基线，但后续问题仍按题意重新计算。
- Claims that must be weakened if evidence is missing: 无全量精确证据时不得称全局最优。
- Conclusion boundary: 全量结果只陈述可行性、服务优先级实现和审计结论；鲁棒性需另有扰动试验。

## Reverse Outline And Review

| Paragraph | Actual message after drafting | Matches planned role? | Evidence complete? | Transition works? | Revision |
|---|---|---|---|---|---|
| P1 | 任务敏感度决定服务规则 | 是 | 是 | 是 | 无 |
| P2 | 所有时空与资源约束写入统一模型 | 是 | 是 | 是 | 无 |
| P3 | 全量算法保持优先级但不声称最优 | 是 | 是 | 是 | 无 |
| P4 | 表图与审计共同支撑可行方案 | 是 | 是 | 是 | 鲁棒性另行补充 |
