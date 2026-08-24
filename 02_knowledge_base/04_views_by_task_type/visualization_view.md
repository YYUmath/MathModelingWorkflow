# visualization_view.md

本文件是任务类型索引视图，不是互斥分类仓库。

同一篇 Case Study 或同一张 Knowledge Card 可以同时出现在多个视图中。

## 索引记录格式

| ID | 标题 | 来源 | task_tags | model_tags | 适用场景 | 硬套风险 |
|---|---|---|---|---|---|---|
| WZU2026_A_figure_table_claim_evidence_map_2026_05_26 | WZU2026 A Figure/Table Claim-Evidence Map | [project map](../../04_projects/WZU2026_A_EV_Battery/09_audit/figure_table_claim_evidence_map_2026-05-26.md); [seed](../06_general_presentation/figure_table_claim_evidence_map_seed.md) | figure_evidence; claim_evidence; project_review | pareto_plot; sensitivity_figure; robustness_summary | 项目图表已经按支持结论和边界进行初步映射 | 缺少 producing-script 和论文位置就直接当模板 |
| external_skill_localization_evidence_boundary | External Skill Localization Evidence Boundary | [index](../00_indices/external_skill_localization_evidence_boundary.md); [figure seed](../06_general_presentation/figure_table_claim_evidence_map_seed.md) | external_skill_filter; figure_evidence; competition_style | nature_figure; claim_evidence_contract | 使用 nature-figure 思想前先转换为竞赛图表证据契约 | 图表高端但没有复现代码和结论支撑 |
| figure_table_claim_evidence_map_seed | Figure/Table Claim-Evidence Map Seed | [reference](../06_general_presentation/figure_table_claim_evidence_map_seed.md); [card](../02_knowledge_cards/visualization/WZU2026_A_pareto_interval_robustness_evidence_stack.md) | result_presentation; claim_evidence; visualization_audit | figure_table_plan; artifact_manifest | 图表进入论文前需要说明支持哪个结论、由哪段代码生成 | 图表漂亮但无法支撑正文结论 |
| CUMCM_2024_C_strategy_heatmap_result_reporting | Strategy Heatmap Result Reporting | [card](../02_knowledge_cards/writing/CUMCM_2024_C_strategy_heatmap_result_reporting.md); [presentation note](../07_official_guidance/source_packets/CUMCM_2024_C_presentation_note.md) | result_presentation; strategy_visualization; heatmap | allocation_matrix; comparative_table; audit_table | 高维种植/配置方案需要用热力图压缩展示 | 图好看但没有可行性审计支撑 |
| CUMCM_2023_A_component_efficiency_layout_reporting | Component Efficiency Layout Reporting | [presentation note](../07_official_guidance/source_packets/CUMCM_2023_A_presentation_note.md); [case](../01_case_studies/CUMCM_2023_A_case_study.md) | mechanism_visualization; layout_plot; feasibility_evidence | component_efficiency_table; layout_scatter; audit_table | 物理机制和布局优化同时出现的论文 | 布局图好看但没有组件效率和约束审计 |
| CUMCM_2023_B_contour_route_reporting | Contour Route Reporting | [card](../02_knowledge_cards/writing/CUMCM_2023_B_contour_route_reporting.md); [presentation note](../07_official_guidance/source_packets/CUMCM_2023_B_presentation_note.md) | result_presentation; route_visualization; metric_reporting | contour_overlay; route_plot; audit_table | 空间测线方案需要同时展示等深线、路径和审计指标 | 只有路线图，没有坐标和漏测/重叠计算 |
| HuaShuCup2026_C_cross_question_flow_and_result_figure_evidence | Cross-Question Flow And Result-Figure Evidence | [card](../02_knowledge_cards/visualization/HuaShuCup2026_C_cross_question_flow_and_result_figure_evidence.md); [audit](../../04_projects/HuaShuCup2026_C_CalcPowerCoordination/09_audit/judge_feedback_workflow_training_audit_20260824.md) | contribution_comparison; solver_evidence; final_render | flowchart; ablation_table; convergence_panel | 多模块联合优化需要集中展示模块增量与求解证据 | 图表很多但贡献分散、纸宽不可读 |
- `WZU2026_A_pareto_interval_robustness_evidence_stack`: use interval, Pareto, sensitivity, and robustness outputs as a layered evidence stack.
