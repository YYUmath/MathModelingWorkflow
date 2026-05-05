# visualization_view.md

本文件是任务类型索引视图，不是互斥分类仓库。

同一篇 Case Study 或同一张 Knowledge Card 可以同时出现在多个视图中。

## 索引记录格式

| ID | 标题 | 来源 | task_tags | model_tags | 适用场景 | 硬套风险 |
|---|---|---|---|---|---|---|
| CUMCM_2025_A_strategy_result_tables_as_visual_evidence | Strategy Result Tables as Visual Evidence | [card](../02_knowledge_cards/visualization/CUMCM_2025_A_strategy_result_tables_as_visual_evidence.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | result_presentation; strategy_comparison; decision_table | optimization_result; sensitivity_analysis; scenario_comparison | 优化策略参数、约束和效果需要同表呈现 | 只列坐标或参数，缺少效果和约束检查 |
| CUMCM_2025_A_result_template_field_mapping | Official Result Template Field Mapping | [card](../02_knowledge_cards/data_processing/CUMCM_2025_A_result_template_field_mapping.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | deliverable_mapping; result_table_design; reproducibility | optimization_output; parameter_mapping | 论文表格需贴近官方模板字段 | 表格字段与交付文件脱节 |
| CUMCM_2025_A_discretization_sensitivity_validation | Discretization Sensitivity Validation | [card](../02_knowledge_cards/validation/CUMCM_2025_A_discretization_sensitivity_validation.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | numerical_validation; sensitivity_analysis; reproducibility | discretization; binary_search; optimization_comparison | 用敏感性表支撑数值稳定性 | 好看的表格不能替代边界测试 |

