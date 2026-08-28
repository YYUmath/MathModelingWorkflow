# Q5 模型接口与有效性审查（简洁合规版）

## 总体判断

- Question-level review draft: 通过。
- Active official template status: unclear；当前文件不得视为最终提交模板。
- Main residual risk: 两个代表方案均位于 `b=4.5`，深高比敏感性只能由代理支持域内的单侧变化验证。

## 模型接口

| 来源 | Q5 使用方式 | 审查结论 |
|---|---|---|
| Q1 闭合降阶物理模型 | 给出流量、入口温度、热源功率的条件关系 | 合规；未伪造多工况数值 |
| Q2 代理模型 | 传播 `a,b,n` 的结构扰动 | 合规；不进行支持域外外推 |
| Q3 综合最优方案 | 作为固定综合偏好下的主要评价对象 | 合规；Q5 不重新定义 Q3 最优 |
| Q4 最小最大后悔方案 | 对照偏好鲁棒与结构扰动稳定 | 合规；两种鲁棒性明确区分 |

## 有效性检查

1. 连续参数采用确定性有界集合，未假设题目未给出的概率分布。
2. `n` 仅采用 `n0±1` 整数场景，未连续化。
3. 稳定性逐指标报告最坏退化率，未设置主观综合分数或可靠性阈值。
4. `rho=1%--5%` 是透明的小范围扰动场景，不声称为真实加工公差。
5. `b=4.5` 的上行扰动不外推；图文均标记为域内单侧结果。
6. 工况变化仅报告机理方向和适用条件，不输出缺少样本支持的精确百分比。

## 复现证据

- 代码：`05_code/generate_q5_robustness_evidence.py`
- 代表方案：`07_tables/q5_final_designs.csv`
- 局部敏感度：`07_tables/q5_final_sensitivity_indices.csv`
- 连续扰动稳定性：`07_tables/q5_final_worstcase_stability.csv`
- 排数离散场景：`07_tables/q5_final_discrete_row_scenarios.csv`
- 工况条件关系：`07_tables/q5_final_operating_conditions.csv`
- 运行摘要：`09_audit/q5_final_clean_run.json`
- 视觉审查：`09_audit/q5_clean_render/`

## 编译与视觉审查

- XeLaTeX 两次编译成功，共 5 页。
- 无未定义引用、无 overfull box。
- 两张核心图同时提供 PDF、SVG 和 PNG；正文使用矢量 PDF。
- 图 1 完整覆盖 `a,b,n` 与 `R*,Delta p*,U*` 的映射关系。
- 图 2 纵轴从零开始，避免夸大两个方案的稳定性差异。

## 结论边界

Q5 的定量结论是问题二代理模型支持域内的结构扰动结果。深高比超过 `4.5` 的物理表现以及运行工况波动的精确幅度，必须由新增仿真或实验数据验证。

