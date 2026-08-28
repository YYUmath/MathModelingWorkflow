# 问题一预测模型筛选段落：写作蓝图

## Metadata

- Contest: 2026年第七届华数杯数学建模竞赛
- Problem: C题
- Question: 问题一（需求预测子模块）
- Section: 预测统计诊断、候选筛选与测试评价
- Active contest profile: 华数杯官方模板；见`08_paper/template_selection_note.md`
- Source model/result files: `09_audit/q1_forecast_statistical_prescreen.md`、`09_audit/q1_type_total_periodicity_analysis.md`、`09_audit/q1_prescreened_forecast_validation.md`、`09_audit/q1_formal_execution_report.md`
- Draft status: drafted，待人工审查

## Section Job And Reader Question

- Section job: 说明为何不采用强季节性或递推模型，以及为何选择XGBoost。
- Reader question: 模型选择是否只依据训练期统计与验证期表现，最终24小时是否保持独立测试？
- Controlling claim: 数据不支持稳定日/周周期；XGBoost在预先确定的三模型候选集上取得最低验证期任务类型总量WAPE，因此被重训后用于一次最终测试。
- Required input from previous section or question: 官方任务到达数据聚合得到的18条小时序列。
- Output passed to the next section or question: 2376--2399小时的三类任务总需求预测和误差边界；不作为基础调度输入。

## Strategy Retrieval

| Strategy | Source cases | Maturity | Why applicable | Unsuitable-condition check | Localization decision |
|---|---|---|---|---|---|
| 数据分析“诊断—筛选—验证—边界”推进 | `competition_paper_structure_and_paragraph_moves.md` | 项目写作规范 | 可避免先看测试集再选模型 | 不把统计诊断写成模型优越性证明 | 以ACF/频谱排除不适用模型，以验证集MWAPE确定模型 |

## Paragraph Role Plan

| Paragraph | Role | Controlling Claim | Evidence | Transition |
|---|---|---|---|---|
| P1 | 诊断 | 细序列高变异、稀疏且1/24/168小时相关弱 | 训练期统计与ACF/频谱图 | 导出候选排除规则 |
| P2 | 选型 | 仅保留收缩周画像、正则化XGBoost和LightGBM；验证集比较总量WAPE | 预筛选表和验证表 | 导出模型锁定 |
| P3 | 验收与边界 | 锁定后全量重训，最终测试WAPE为28.53%；细粒度误差高 | 最终测试表、预测图 | 说明预测不驱动调度 |

## Evidence And Figure Table Plan

| Claim | Evidence | Figure or table | Insertion point | Written interpretation | Boundary |
|---|---|---|---|---|---|
| 无稳定日/周周期 | ACF(24)、ACF(168)接近0，相位解释率低 | `q1_type_total_periodicity_acf_spectrum.png` | 模型筛选前 | 局部谱峰未获相位剖面支持 | ACF不排除所有非线性关系 |
| XGBoost在候选中胜出 | 验证期MWAPE为34.28% | `q1_prescreened_validation_metrics.csv` | 候选模型比较后 | 主指标为三类总量MWAPE | 差距有限，不称压倒性优势 |
| 最终外推误差可量化 | 最终测试MWAPE28.53%、细粒度WAPE66.12% | `q1_forecast_vs_actual.png` | 最终预测结果 | 总量可作短期参考 | 仅评价24小时，不替代实际调度 |

## Transition And Boundary Plan

- Previous section link: 数据统计说明预测对象的区域与类型异质性。
- Internal transition risks: 不得把频谱局部峰值写成稳定周期，也不得用测试误差反向选择模型。
- Next section link: 输出仅供需求预测评价，调度段读取相同窗口的实际任务。
- Claims that must be weakened if evidence is missing: 无验证表时不得称XGBoost优于其他模型。
- Conclusion boundary: 不将细粒度预测误差隐去，不将预测结果作为调度可行性依据。

## Reverse Outline And Review

| Paragraph | Actual message after drafting | Matches planned role? | Evidence complete? | Transition works? | Revision |
|---|---|---|---|---|---|
| P1 | 训练期不支持强季节假设 | 是 | 是 | 是 | 无 |
| P2 | 验证集而非测试集选定XGBoost | 是 | 是 | 是 | 无 |
| P3 | 报告最终误差并限定使用范围 | 是 | 是 | 是 | 无 |
