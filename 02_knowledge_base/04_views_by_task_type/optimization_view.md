# optimization_view.md

本文件是任务类型索引视图，不是互斥分类仓库。

同一篇 Case Study 或同一张 Knowledge Card 可以同时出现在多个视图中。

## 索引记录格式

| ID | 标题 | 来源 | task_tags | model_tags | 适用场景 | 硬套风险 |
|---|---|---|---|---|---|---|
| CUMCM_2025_A_progressive_resource_expansion | Progressive Resource Expansion Decomposition | [card](../02_knowledge_cards/problem_decomposition/CUMCM_2025_A_progressive_resource_expansion.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | subproblem_decomposition; progressive_modeling; resource_expansion | mechanism_modeling; optimization_pipeline; task_graph | 固定计算到多资源优化的递进式题目 | 把互不相关的多问误写为优化链 |
| CUMCM_2025_A_kinematics_to_bool_interval_interface | Kinematics to Boolean Interval Interface | [card](../02_knowledge_cards/model_interfaces/CUMCM_2025_A_kinematics_to_bool_interval_interface.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | model_interface; objective_function_design; temporal_window | kinematics; boolean_indicator; interval_union | 用事件窗口长度作为优化目标 | 多资源窗口重叠时重复累计 |
| CUMCM_2025_A_result_template_field_mapping | Official Result Template Field Mapping | [card](../02_knowledge_cards/data_processing/CUMCM_2025_A_result_template_field_mapping.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | deliverable_mapping; result_table_design; reproducibility | optimization_output; parameter_mapping | 优化结果需要填入官方结果模板 | 算出目标值但交付字段不完整 |
| CUMCM_2025_A_decomposition_and_artifact_verification_risk | Decomposition and Artifact Verification Risk | [card](../02_knowledge_cards/pitfalls/CUMCM_2025_A_decomposition_and_artifact_verification_risk.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | risk_audit; decomposition_risk; deliverable_verification | decomposition_optimization; assignment_model; heuristic_search | 高维全局优化拆成分配和局部优化 | 分解后丢失全局耦合仍声称全局最优 |
| mechanism_event_window_resource_expansion_pipeline | Mechanism Event-Window Resource Expansion Pipeline | [pattern](../03_pipeline_patterns/mechanism_event_window_resource_expansion_pipeline.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | mechanism_modeling; event_window; resource_expansion; scheduling; decomposition_optimization | state_equation; boolean_indicator; interval_union; continuous_optimization; assignment_model | 动态机制 + 事件窗口 + 多资源策略优化 | 没有共享事件接口时不应套用 |

