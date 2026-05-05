---
card_id: CUMCM_2025_A_discretization_sensitivity_validation
source_paper: 00_raw_papers/CUMCM/2025_A/excellent_papers/paper_A.pdf
source_case: 02_knowledge_base/01_case_studies/CUMCM_2025_A_paper_A_case_study.md
knowledge_type: validation_pattern
task_tags: [numerical_validation, sensitivity_analysis, reproducibility]
model_tags: [discretization, binary_search, optimization_comparison]
data_tags: [sampling_points, step_size, objective_value]
domain_tags: [spatial_geometry, smoke_screen, continuous_time_model]
pipeline_position: model_solution_to_result_reliability
input_type: numerical approximation settings and repeated solution results
output_type: evidence that result is stable under reasonable numerical settings
---

# Discretization Sensitivity Validation

## Applicable Conditions

适用于连续时间、连续空间模型需要用采样、网格、离散点或二分搜索近似求解的场景，尤其是边界判定会影响目标函数值的模型。

## Unsuitable Conditions

不适用于完全解析求解且没有数值近似误差的模型。若主要误差来自数据噪声或参数估计，而非离散精度，应使用统计检验、交叉验证或不确定性分析。

## Reusable Parts

- 改变采样点数、步长或搜索精度，观察关键目标值是否稳定。
- 把敏感性结果做成小表，显示数值设置和结果变化。
- 对边界型布尔判定模型，重点检查临界点附近是否漏判。
- 可用另一类优化算法或搜索策略做结果对照，增强可信度。

## Non-Reusable Parts

- 本题使用的圆柱采样点数、具体误差阈值和遮蔽时长数值不可迁移。
- 采样点数稳定不代表物理模型真实，只能说明数值实现相对稳定。
- 对高维随机优化，单次算法对照不足以证明全局最优。

## Recommended Combinations

与“几何可见性判定”“区间搜索接口”“优化算法结果对比”组合。

## Risk of Blind Imitation

低到中。风险在于只展示一组好看的敏感性表，而不说明为什么选择这些采样范围，也不检查边界案例。

## Reproduction Suggestions

至少测试三档精度：粗、中、细。若目标值变化趋于稳定，再报告采用的默认精度。对随机算法需固定随机种子并重复运行多次。
