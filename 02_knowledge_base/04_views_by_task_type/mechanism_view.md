# mechanism_view.md

本文件是任务类型索引视图，不是互斥分类仓库。

同一篇 Case Study 或同一张 Knowledge Card 可以同时出现在多个视图中。

## 索引记录格式

| ID | 标题 | 来源 | task_tags | model_tags | 适用场景 | 硬套风险 |
|---|---|---|---|---|---|---|
| WZU2026_A_regulation_scenario_capacity_interface | Regulation-Scenario-Capacity Interface | [card](../02_knowledge_cards/model_interfaces/WZU2026_A_regulation_scenario_capacity_interface.md); official: `04_projects/WZU2026_A_EV_Battery/00_problem/problem_statement.pdf`; project: `04_projects/WZU2026_A_EV_Battery`; case: `04_projects/WZU2026_A_EV_Battery/03_notes/final_optimized_route.md` | policy_compliance; scenario_analysis; capacity_interval; multi_stage_modeling | regulation_threshold; mass_energy_coupling; pareto_analysis; robustness | 政策阈值、整备质量、电耗和续航之间有明确物理接口 | 把法规认证模型和场景使用模型混为一谈 |
| CUMCM_2024_A_sequential_path_constraint_chain | Sequential Path-Constraint Chain | [case](../01_case_studies/CUMCM_2024_A_case_study.md); [card](../02_knowledge_cards/problem_decomposition/CUMCM_2024_A_sequential_path_constraint_chain.md) | mechanism; geometric_kinematics; feasibility_boundary; scalar_search | state_iteration; collision_gate; bisection; path_handoff | 刚体链条沿给定路径运动，后续问题复用前序状态模块 | 把五问拆成互不相干的模型 |
| CUMCM_2024_A_spiral_position_velocity_iteration | Spiral Position-Velocity Iteration | [card](../02_knowledge_cards/model_modules/CUMCM_2024_A_spiral_position_velocity_iteration.md); official guidance: `02_knowledge_base/07_official_guidance/CUMCM_2024_A_official_guidance_note.md` | geometric_kinematics; position_iteration; velocity_iteration | archimedean_spiral; fixed_distance_constraint; tangent_velocity | 显式路径上的连接体位置和速度递推 | 未验证距离残差和速度一致性 |
| CUMCM_2024_A_path_segment_handoff_interface | Path Segment Handoff Interface | [card](../02_knowledge_cards/model_interfaces/CUMCM_2024_A_path_segment_handoff_interface.md) | piecewise_path; state_handoff; model_interface | segment_classifier; spiral_arc_spiral; tangency | 螺线-圆弧-圆弧-螺线等分段路径 | 分段边界分类错误导致后续速度错误 |
| CUMCM_2023_A_optical_efficiency_component_chain | Optical Efficiency Component Chain | [card](../02_knowledge_cards/problem_decomposition/CUMCM_2023_A_optical_efficiency_component_chain.md); [pipeline](../03_pipeline_patterns/optical_efficiency_structured_search_pipeline.md) | mechanism_modeling; optical_efficiency; component_decomposition | solar_position; DNI; cosine_efficiency; truncation_efficiency | 光学/物理机制先拆成可验证组件，再聚合成输出 | 只报总效率，不解释组件来源 |
| CUMCM_2023_A_mirror_coordinate_normal_interface | Mirror Coordinate Normal Interface | [card](../02_knowledge_cards/model_interfaces/CUMCM_2023_A_mirror_coordinate_normal_interface.md) | coordinate_transform; vector_geometry; ray_modeling | mirror_normal; reflected_ray; vertex_geometry | 后续损失模型依赖物体姿态和局部坐标 | 坐标转换错误会污染所有效率 |
| CUMCM_2023_A_truncation_cone_ray_model | Truncation Cone-Ray Model | [card](../02_knowledge_cards/model_modules/CUMCM_2023_A_truncation_cone_ray_model.md) | truncation_efficiency; cone_ray; receiver_interception | ray_sampling; integral_model; receiver_hit_test | 有限接收器只能接收部分反射光束 | 把截断效率也简单当平行光处理 |
| CUMCM_2023_B_slope_swath_geometry_chain | Slope Swath Geometry Chain | [card](../02_knowledge_cards/problem_decomposition/CUMCM_2023_B_slope_swath_geometry_chain.md); [pipeline](../03_pipeline_patterns/bathymetry_swath_partition_line_design_pipeline.md) | mechanism_modeling; geometric_coverage; swath_width | trigonometric_geometry; slope_plane; overlap_rate | 覆盖宽度由深度、坡度和航向共同决定 | 先做路径优化，后补几何公式 |
| CUMCM_2023_B_asymmetric_overlap_interface | Asymmetric Overlap Interface | [card](../02_knowledge_cards/model_interfaces/CUMCM_2023_B_asymmetric_overlap_interface.md) | overlap_definition; model_interface; geometric_validation | left_right_swath; asymmetric_width; angle_formula | 坡面左右覆宽不对称，重叠率定义要一致 | 换航向后仍沿用平底单宽度公式 |
