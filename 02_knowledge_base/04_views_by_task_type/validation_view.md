# validation_view.md

本文件是任务类型索引视图，不是互斥分类仓库。

同一篇 Case Study 或同一张 Knowledge Card 可以同时出现在多个视图中。

## 索引记录格式

| ID | 标题 | 来源 | task_tags | model_tags | 适用场景 | 硬套风险 |
|---|---|---|---|---|---|---|
| CUMCM_2025_A_discretization_sensitivity_validation | Discretization Sensitivity Validation | [card](../02_knowledge_cards/validation/CUMCM_2025_A_discretization_sensitivity_validation.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | numerical_validation; sensitivity_analysis; reproducibility | discretization; binary_search; optimization_comparison | 连续时空或边界判定模型的数值稳定性检查 | 只展示单组结果而不测边界和精度 |
| CUMCM_2025_A_kinematics_to_bool_interval_interface | Kinematics to Boolean Interval Interface | [card](../02_knowledge_cards/model_interfaces/CUMCM_2025_A_kinematics_to_bool_interval_interface.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | model_interface; objective_function_design; temporal_window | kinematics; boolean_indicator; interval_union | 审计事件窗口目标是否可复现 | 事件定义与官方目标不一致 |
| CUMCM_2025_A_result_template_field_mapping | Official Result Template Field Mapping | [card](../02_knowledge_cards/data_processing/CUMCM_2025_A_result_template_field_mapping.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | deliverable_mapping; result_table_design; reproducibility | optimization_output; parameter_mapping | 结果文件、模板字段和论文表格一致性检查 | 只读正文不核验附件 |
| CUMCM_2025_A_decomposition_and_artifact_verification_risk | Decomposition and Artifact Verification Risk | [card](../02_knowledge_cards/pitfalls/CUMCM_2025_A_decomposition_and_artifact_verification_risk.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | risk_audit; decomposition_risk; deliverable_verification | decomposition_optimization; assignment_model; heuristic_search | 终审分解优化和交付可追溯性 | 忽略缺失结果文件或代码不可复核 |

