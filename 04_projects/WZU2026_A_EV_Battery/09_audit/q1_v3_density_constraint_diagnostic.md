# 问题一能量密度退化诊断

本报告由 `05_code/q1_v3_solver.py` 自动生成，用于检查工程因素指标化后是否仍出现“电池包能量密度越大越好”的退化现象。

## 诊断结论

未退化：两类场景推荐方案并未同时贴住能量密度上界。

能量密度上界：200.00 Wh/kg。

当前推荐方案：

| scenario_label | capacity_kwh | battery_mass_kg | energy_density_wh_per_kg | eta_usable | thermal_durability_index | lightweight_kg | scenario_range_km | H | total_cost_yuan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 城市通勤 | 53.58 | 295 | 181.6 | 0.8924 | 0.9987 | 200 | 454.7 | 0.4741 | 52865.3 |
| 长途出行 | 92.63 | 510 | 181.6 | 0.8898 | 1.934 | 200 | 600.3 | 0.6067 | 84106.1 |


## 代码中的硬性判定

- 政策合规硬判定：`E_cert <= E_lim`；
- 分场景容量筛选：`chi_s R_s >= D_s`；
- 容量、能量密度和电池包质量只作为枚举变量范围，不额外设置工程紧约束。

## 工程因素的指标化处理

- 可用系数 `eta` 控制在 `0.86 <= eta <= 0.92`，并随高能量密度和大容量包保守折减；
- 热管理、耐久性和电芯一致性压力通过 `I_th` 进入安全裕度代理指标；
- 整备质量增幅进入性能惩罚指标；
- 底盘布置、整车质量、操控性能等题目第三段因素用于解释安全、体验和性能指标的构造依据，不作为单独硬约束主导可行域。

## 诊断表

| scope | count | max_energy_density | share_at_upper_density | recommended_energy_density | recommended_at_upper_density | min_thermal_index | max_thermal_index | min_eta | max_eta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| policy_feasible | 11496 | 200 | 0.03166 | nan | nan | 0.5456 | 3.383 | 0.86 | 0.92 |
| city_scenario_feasible | 11225 | 200 | 0.03118 | 181.6 | False | 0.5456 | 3.383 | 0.86 | 0.92 |
| city_pareto | 2614 | 200 | 0.01721 | 181.6 | False | 0.6121 | 3.383 | 0.86 | 0.9181 |
| long_scenario_feasible | 3307 | 200 | 0.0375 | 181.6 | False | 1.699 | 3.383 | 0.86 | 0.9164 |
| long_pareto | 292 | 200 | 0.08904 | 181.6 | False | 1.857 | 3.383 | 0.86 | 0.9017 |

