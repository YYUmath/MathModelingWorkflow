---
card_id: CUMCM_2025_A_strategy_result_tables_as_visual_evidence
source_paper: 00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf
source_case: 02_knowledge_base/01_case_studies/CUMCM_2025_A_paper_A_case_study.md
knowledge_type: visualization_pattern
task_tags: [result_presentation, strategy_comparison, decision_table]
model_tags: [optimization_result, sensitivity_analysis, scenario_comparison]
data_tags: [strategy_table, duration_table, coordinate_output]
domain_tags: [smoke_screen, UAV_tasking, missile_interception]
pipeline_position: result_analysis_to_paper_presentation
input_type: optimized strategies and validation metrics
output_type: compact tables that connect decisions with effectiveness
---

# Strategy Result Tables as Visual Evidence

## Applicable Conditions

适用于优化题的主要成果是策略参数、坐标、时间、分配关系和目标函数值，且读者需要检查策略是否满足约束。

## Unsuitable Conditions

不适用于结果主要是空间形态、时间演化过程或网络结构的题目；这些情形还需要轨迹图、热力图、甘特图或网络图辅助。若只用表格呈现复杂时空关系，解释力会不足。

## Reusable Parts

- 用策略表同时展示决策变量和效果指标，使“怎么做”和“效果如何”在同一证据链中出现。
- 用对比表展示不同算法、不同采样精度或不同方案的结果差异。
- 表格字段应贴近官方提交模板，减少论文结果和交付文件之间的断裂。
- 对多资源问题，表格应包含资源编号、任务编号、投放/执行顺序和效果指标。

## Non-Reusable Parts

- 本题具体坐标列、起爆点列和有效干扰时长列属于烟幕投放问题。
- 表中具体数值和最优方案不能复用。
- 若其他题更关注连续过程，单纯表格不足以支撑结论。

## Recommended Combinations

与“官方模板字段映射”“模型接口审计”“数值验证结果展示”组合。

## Risk of Blind Imitation

中。常见问题是表格看似完整，但没有说明这些字段如何由模型计算得到，或缺少约束检查列。

## Reproduction Suggestions

表格设计时至少包含三类列：资源/对象编号、关键决策变量、效果或约束验证指标。对复杂策略可再配一张时间轴或空间轨迹图，不要只堆坐标。
