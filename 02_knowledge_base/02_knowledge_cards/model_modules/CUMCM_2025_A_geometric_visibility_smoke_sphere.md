---
card_id: CUMCM_2025_A_geometric_visibility_smoke_sphere
source_paper: 00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf
source_case: 02_knowledge_base/01_case_studies/CUMCM_2025_A_paper_A_case_study.md
knowledge_type: model_module
task_tags: [geometric_visibility, binary_state_judgment, mechanism_modeling]
model_tags: [line_sphere_intersection, cylinder_target, kinematics]
data_tags: [object_coordinates, target_geometry, smoke_radius, time_series_positions]
domain_tags: [smoke_screen, spatial_geometry, missile_interception]
pipeline_position: mechanism_modeling_to_objective_function
input_type: positions of missile, target region, and smoke cloud at time t
output_type: boolean indicator of whether target is effectively obscured at time t
---

# Geometric Visibility Judgment With Smoke Sphere

## Applicable Conditions

适用于遮挡、遮蔽、可见性、拦截窗口等问题，其中目标可表示为几何区域，遮蔽物可表示为球、圆、柱、盒等规则几何体，且每个对象的位置可随时间计算。

## Unsuitable Conditions

不适用于遮蔽效果主要由浓度扩散、风场湍流、传感器概率探测或非规则三维形体决定的场景。若目标不是规则几何体，单纯线段相交判定会过度简化。

## Reusable Parts

- 把“是否有效遮蔽”转化为导弹视线、目标区域和烟幕几何体之间的相交判定。
- 以统一时刻 `t` 计算所有对象状态，再进行空间判定。
- 将判定结果封装成布尔函数，供优化目标、区间搜索和多弹合并调用。
- 注意目标是体而不是点，避免用目标中心点代替整个保护对象。

## Non-Reusable Parts

- 烟幕半径、有效时长、目标尺寸、导弹速度等本题参数不可迁移。
- 球状烟幕、圆柱真目标和直线视线是假设结构，不适用于复杂形状或概率探测模型。
- 本题的“导弹直指假目标”几何关系不可作为一般场景默认条件。

## Recommended Combinations

与“统一时间变量运动学接口”“有效时间区间并集”“离散采样敏感性验证”组合使用。

## Risk of Blind Imitation

中。主要风险是把真实遮蔽机制过度几何化，或者把目标简化为单点后导致有效遮蔽时间被高估。

## Reproduction Suggestions

实现时建议先写独立函数 `is_obscured(t, states, geometry)`，再用少量人工构造样例测试：明显遮蔽、明显不遮蔽、边界相切、目标部分被遮蔽四类情况。
