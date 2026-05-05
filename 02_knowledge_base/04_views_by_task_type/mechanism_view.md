# mechanism_view.md

本文件是任务类型索引视图，不是互斥分类仓库。

同一篇 Case Study 或同一张 Knowledge Card 可以同时出现在多个视图中。

## 索引记录格式

| ID | 标题 | 来源 | task_tags | model_tags | 适用场景 | 硬套风险 |
|---|---|---|---|---|---|---|
| CUMCM_2025_A_geometric_visibility_smoke_sphere | Geometric Visibility Judgment With Smoke Sphere | [card](../02_knowledge_cards/model_modules/CUMCM_2025_A_geometric_visibility_smoke_sphere.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | geometric_visibility; binary_state_judgment; mechanism_modeling | line_sphere_intersection; cylinder_target; kinematics | 规则几何体遮挡/遮蔽/可见性判定 | 将复杂扩散或概率探测硬化为几何相交 |
| CUMCM_2025_A_kinematics_to_bool_interval_interface | Kinematics to Boolean Interval Interface | [card](../02_knowledge_cards/model_interfaces/CUMCM_2025_A_kinematics_to_bool_interval_interface.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | model_interface; objective_function_design; temporal_window | kinematics; boolean_indicator; interval_union | 状态方程输出需要转为事件窗口目标 | 时间零点、坐标系或事件定义不一致 |
| CUMCM_2025_A_progressive_resource_expansion | Progressive Resource Expansion Decomposition | [card](../02_knowledge_cards/problem_decomposition/CUMCM_2025_A_progressive_resource_expansion.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | subproblem_decomposition; progressive_modeling; resource_expansion | mechanism_modeling; optimization_pipeline; task_graph | 多问共享同一机制模块并逐步增加资源 | 子问题若无真实接口会变成强行递进 |
| CUMCM_2025_A_mechanism_to_optimization_narrative | Mechanism-to-Optimization Narrative | [card](../02_knowledge_cards/writing/CUMCM_2025_A_mechanism_to_optimization_narrative.md); official: `00_raw_papers/CUMCM/2025_A/problem_statement.pdf`; paper: `00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf`; case: [case](../01_case_studies/CUMCM_2025_A_paper_A_case_study.md) | paper_structure; model_explanation; result_traceability | mechanism_modeling; optimization_model; validation | 机制模型先行、后续优化逐步扩展的论文 | 没有共享机制时硬写统一主线 |

