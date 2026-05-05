---
card_id: CUMCM_2025_A_kinematics_to_bool_interval_interface
source_paper: 00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf
source_case: 02_knowledge_base/01_case_studies/CUMCM_2025_A_paper_A_case_study.md
knowledge_type: model_interface
task_tags: [model_interface, objective_function_design, temporal_window]
model_tags: [kinematics, boolean_indicator, interval_union]
data_tags: [time_variable, state_functions, event_times]
domain_tags: [smoke_screen, UAV_tasking, spatial_geometry]
pipeline_position: state_model_to_optimization
input_type: time-indexed position functions and event-time decisions
output_type: valid obscuration intervals and total duration objective
---

# Kinematics to Boolean Interval Interface

## Applicable Conditions

适用于先有运动状态模型、再需要判断某种事件是否成立并统计持续时间的问题，例如遮蔽、覆盖、连通、占用、碰撞风险或服务窗口。

## Unsuitable Conditions

不适用于目标函数不是时间窗口长度、或状态不能按统一时间变量计算的题目。若事件具有记忆效应、累积剂量效应或随机状态转移，简单布尔区间接口不够。

## Reusable Parts

- 运动学模型只负责输出对象位置，不直接写优化目标。
- 判定模块把位置输入转成 `true/false` 事件状态。
- 目标函数对事件状态求时间长度或区间并集，避免重复计算重叠窗口。
- 固定策略、单资源优化和多资源优化共用同一接口。

## Non-Reusable Parts

- 本题的事件含义是“烟幕有效遮蔽真目标”，其他题需重新定义事件。
- 起爆后 20 s 有效、云团下沉等事件边界属于本题物理设定。
- 区间并集是否跨目标合并，必须由原题目标函数决定，不能默认。

## Recommended Combinations

与“几何遮蔽判定模块”“多烟幕有效时间区间并集”“固定参数验证模型”组合。

## Risk of Blind Imitation

中。常见误用是把多个事件时长直接相加，忽略重叠；或把不同目标、不同对象的事件窗口混合成一个没有物理意义的总时长。

## Reproduction Suggestions

代码中建议将接口分三层：`state_at(t)`、`event_bool(t)`、`merge_intervals(events)`。每层单独测试，避免优化算法掩盖接口错误。
