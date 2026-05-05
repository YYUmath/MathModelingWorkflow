# writing_view.md

本文件是任务类型索引视图，不是互斥分类仓库。

同一篇 Case Study 或同一张 Knowledge Card 可以同时出现在多个视图中。

## 索引记录格式

| ID | 标题 | 来源 | task_tags | model_tags | 适用场景 | 硬套风险 |
|---|---|---|---|---|---|---|
| CUMCM_2025_A_mechanism_to_optimization_narrative | Mechanism-to-Optimization Narrative | [card](../02_knowledge_cards/writing/CUMCM_2025_A_mechanism_to_optimization_narrative.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | paper_structure; model_explanation; result_traceability | mechanism_modeling; optimization_model; validation | 先机制建模、再逐步优化扩展的论文写作 | 无共享机制时强行统一叙事 |
| CUMCM_2025_A_progressive_resource_expansion | Progressive Resource Expansion Decomposition | [card](../02_knowledge_cards/problem_decomposition/CUMCM_2025_A_progressive_resource_expansion.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | subproblem_decomposition; progressive_modeling; resource_expansion | mechanism_modeling; optimization_pipeline; task_graph | 需要解释多问递进关系的论文 | 把题目顺序当成模型链条 |
| CUMCM_2025_A_strategy_result_tables_as_visual_evidence | Strategy Result Tables as Visual Evidence | [card](../02_knowledge_cards/visualization/CUMCM_2025_A_strategy_result_tables_as_visual_evidence.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | result_presentation; strategy_comparison; decision_table | optimization_result; sensitivity_analysis; scenario_comparison | 写结果分析时连接策略表和结论 | 只报告算法最优值，不说明策略含义 |

