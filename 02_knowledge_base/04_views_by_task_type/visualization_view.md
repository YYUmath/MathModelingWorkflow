# visualization_view.md

本文件是任务类型索引视图，不是互斥分类仓库。

同一篇 Case Study 或同一张 Knowledge Card 可以同时出现在多个视图中。

## 索引记录格式

| ID | 标题 | 来源 | task_tags | model_tags | 适用场景 | 硬套风险 |
|---|---|---|---|---|---|---|
| CUMCM_2024_C_strategy_heatmap_result_reporting | Strategy Heatmap Result Reporting | [card](../02_knowledge_cards/writing/CUMCM_2024_C_strategy_heatmap_result_reporting.md); [presentation note](../07_official_guidance/source_packets/CUMCM_2024_C_presentation_note.md) | result_presentation; strategy_visualization; heatmap | allocation_matrix; comparative_table; audit_table | 高维种植/配置方案需要用热力图压缩展示 | 图好看但没有可行性审计支撑 |
| CUMCM_2023_A_component_efficiency_layout_reporting | Component Efficiency Layout Reporting | [presentation note](../07_official_guidance/source_packets/CUMCM_2023_A_presentation_note.md); [case](../01_case_studies/CUMCM_2023_A_case_study.md) | mechanism_visualization; layout_plot; feasibility_evidence | component_efficiency_table; layout_scatter; audit_table | 物理机制和布局优化同时出现的论文 | 布局图好看但没有组件效率和约束审计 |
| CUMCM_2023_B_contour_route_reporting | Contour Route Reporting | [card](../02_knowledge_cards/writing/CUMCM_2023_B_contour_route_reporting.md); [presentation note](../07_official_guidance/source_packets/CUMCM_2023_B_presentation_note.md) | result_presentation; route_visualization; metric_reporting | contour_overlay; route_plot; audit_table | 空间测线方案需要同时展示等深线、路径和审计指标 | 只有路线图，没有坐标和漏测/重叠计算 |
- `WZU2026_A_pareto_interval_robustness_evidence_stack`: use interval, Pareto, sensitivity, and robustness outputs as a layered evidence stack.
