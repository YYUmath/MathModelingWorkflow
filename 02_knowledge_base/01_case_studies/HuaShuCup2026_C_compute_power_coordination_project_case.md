# HuaShuCup 2026 C Project Case: 算—储—电协同调度

## 1. Source And Evidence Boundary

| Item | Status | Evidence | Confidence | Boundary |
|---|---|---|---|---|
| 赛题与附件约束审计 | project-local derived note used | `04_projects/HuaShuCup2026_C_CalcPowerCoordination/01_problem_understanding/official_attachment1_constraint_contract.md` | high | 本卡不把本项目当作官方优秀论文，也不提交原始附件。 |
| 问题一正式预测结果 | available | `07_tables/q1_formal/q1_formal_forecast_metrics.csv` | high | 仅复用“训练—验证—最终测试”的流程，不复用数值。 |
| 问题二正式方案表 | available | `07_tables/q2_formal_epsilon_revised_20260808/q2_formal_scheme_comparison.csv` | high | 固定储能轨迹是本题条件。 |
| 问题三锚点与平衡方案 | available | `07_tables/q3_formal/q3_scheme_comparison.csv` | high | 结论依赖本题新能源与外送边界。 |
| 问题四场景结果 | available | `07_tables/q4_joint/q4_joint_reference_comparison.csv`; `07_tables/q4_scenarios/q4_scenario_comparison.csv` | medium-high | 联合搜索为启发式，非全局最优证明。 |
| 原长稿可编辑性 | incomplete | project-local manuscript audit | high | 原文件不进入公开知识库；这里只保留“源文件需真实可编辑”的审计结论。 |

## 2. Problem Essence

这是一个多区域数据中心中“任务侧时空柔性—设施负荷—能源侧跨时储能”耦合问题。核心不是分别预测、迁移或充放电，而是保证每一次决策传递都保持任务服务可行、功率账本正确、SOC 可回补且结果可追溯。

## 3. Verified Whole-Problem Chain

```text
分层 GPU 需求序列
-> 训练/验证/测试预测
-> 任务 SLA 与容量可行域
-> 固定储能下的负荷边际结算
-> 严格 SOC 回补的储能 LP
-> 任务候选搜索 + 能源 LP 精确复核
-> 扰动与碳预算边界
-> 策略、图表与可复现结论
```

## 4. Key Model Interfaces

| Producer | Consumer | Interface | Main audit |
|---|---|---|---|
| 预测与任务字段 | 基础调度 | 到达、服务时延、最晚完成时刻、GPU/功率容量 | 实时任务到达即开工；全部任务在 2406 小时边界前结清。 |
| 任务调度 | 问题二能源结算 | AI IT 负荷经 PUE 变为设施负荷变化 | GridCharge 不得被任务迁移错误扣减。 |
| 固定设施负荷 | 问题三 LP | 购电、新能源、充放电、SOC | 所有优化方案满足终端 SOC 回补。 |
| 任务候选方案 | 问题四能源 LP | 区域—时段设施负荷 | 候选仅在 SLA、完成期限和容量均可行时接受。 |
| 优化输出 | 论文结论 | 指标、约束审计、图表与代码路径 | 不可行附件状态仅作运行状态对照。 |

## 5. Strengths

1. 把“供负荷购电”与“储能充电购电”分离，避免固定储能状态下的伪减排；
2. 对储能同优解使用二阶段去退化，避免把求解器任一代表解解释为策略因果；
3. 把任务侧启发式搜索和能源侧 LP 精确审计结合，兼顾规模与可行性；
4. 明确报告碳预算不可行边界，而不是只展示成功情景。

## 6. Risks And Non-Transferable Parts

- 不得把本题的电价、碳强度、PUE、SOC、迁移量、WAPE 或减排幅度转用于其他题；
- 不得把启发式候选搜索写成全局最优；
- “碳排为零”是给定能源和外送边界下的结果，不能泛化为储能模型的必然性质；
- 长稿中若仅保留 PDF 或把 TeX 源逐行放入 Word，会失去图件、样式和可编辑性；
- 本项目是项目复盘材料，不能作为优秀论文语言正例。

## 7. Recommended Knowledge Assets

| Asset | Type |
|---|---|
| `HuaShuCup2026_C_predict_then_service_feasible_dispatch` | model module |
| `HuaShuCup2026_C_fixed_storage_gridcharge_marginal_accounting` | model interface |
| `HuaShuCup2026_C_multiobjective_storage_anchor_degeneracy_guard` | validation pattern |
| `HuaShuCup2026_C_task_energy_decomposition_lp_recheck` | model interface |
| `HuaShuCup2026_C_long_paper_claim_evidence_format_audit` | writing pattern |
| `HuaShuCup2026_C_cross_question_flow_and_result_figure_evidence` | visualization pattern |
