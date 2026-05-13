# 第三问 clean 版运行报告

## 求解说明

第三问在第一问政策合规候选集和第二问分场景优化目标基础上，新增等效轻量化技术组合、
容量增益指标、关键参数敏感性和 Monte Carlo 情景鲁棒性分析。技术组合减重是情景参数，
不是 CTP、CTB、CTC 或全铝车身的单项真实实测值。

## 基准最优方案

| 场景 | 代表性最优容量(kWh) | 能量密度(Wh/kg) | 电池质量(kg) | 技术组合 | 等效减重(kg) | 场景续航(km) | 综合得分 | 成本代理(元) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 城市通勤 | 43.622 | 193.878 | 225.000 | CTC+全铝 | 200.000 | 377.034 | 0.965 | 44897.959 |
| 长途出行 | 95.000 | 200.000 | 475.000 | CTC+全铝 | 200.000 | 605.941 | 0.957 | 86000.000 |

## 技术减重--容量增益

| 场景 | 技术组合 | 等效减重(kg) | 容量下界(kWh) | 容量上界(kWh) | 下界下降(kWh) | 容量收益(kWh/万元) |
| --- | --- | --- | --- | --- | --- | --- |
| 城市通勤 | 无轻量化 | 0.000 | 44.571 | 130.000 | 0.000 | nan |
| 城市通勤 | CTP | 100.000 | 41.837 | 130.000 | 2.735 | 5.469 |
| 城市通勤 | CTB | 125.000 | 41.112 | 130.000 | 3.459 | 5.535 |
| 城市通勤 | CTC | 150.000 | 40.500 | 130.000 | 4.071 | 5.429 |
| 城市通勤 | CTC+全铝 | 200.000 | 40.000 | 130.000 | 4.571 | 4.571 |
| 长途出行 | 无轻量化 | 0.000 | 105.959 | 130.000 | 0.000 | nan |
| 长途出行 | CTP | 100.000 | 99.357 | 130.000 | 6.602 | 13.204 |
| 长途出行 | CTB | 125.000 | 97.653 | 130.000 | 8.306 | 13.290 |
| 长途出行 | CTC | 150.000 | 95.878 | 130.000 | 10.082 | 13.442 |
| 长途出行 | CTC+全铝 | 200.000 | 92.633 | 130.000 | 13.327 | 13.327 |

## 参数敏感性

| 场景 | 参数 | 容量敏感性 | 成本敏感性 | 下界敏感性 | 是否方案切换 |
| --- | --- | --- | --- | --- | --- |
| 城市通勤 | 能量密度技术水平 | 0.055 | 0.043 | 0.000 | False |
| 长途出行 | 能量密度技术水平 | -0.032 | -0.028 | -0.024 | False |
| 城市通勤 | 轻量化减重幅度 | -0.149 | 0.107 | 0.000 | False |
| 长途出行 | 轻量化减重幅度 | -0.105 | 0.023 | -0.142 | False |
| 城市通勤 | 电池单价 | 0.000 | 0.777 | 0.000 | False |
| 长途出行 | 电池单价 | 0.000 | 0.884 | 0.000 | False |
| 城市通勤 | 轻量化成本系数 | 0.000 | 0.223 | 0.000 | False |
| 长途出行 | 轻量化成本系数 | 0.000 | 0.116 | 0.000 | False |
| 城市通勤 | 电耗限值标准系数 | 0.000 | 0.000 | 0.000 | False |
| 长途出行 | 电耗限值标准系数 | 0.000 | 0.000 | 0.000 | False |

## 鲁棒性摘要

| scenario | scenario_label | n_samples | feasible_rate | capacity_mean_kwh | capacity_q05_kwh | capacity_q50_kwh | capacity_q95_kwh | cost_mean_yuan | modal_package | modal_package_frequency |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| city | 城市通勤 | 160 | 1.000 | 43.420 | 42.520 | 43.325 | 44.317 | 45184.603 | CTC+全铝 | 1.000 |
| long | 长途出行 | 160 | 1.000 | 96.238 | 94.113 | 96.354 | 98.041 | 87791.092 | CTC+全铝 | 1.000 |

## 输出文件

- `05_code/q3_clean_solver.py`
- `07_tables/q3_clean_technology_packages.csv`
- `07_tables/q3_clean_base_optima.csv`
- `07_tables/q3_clean_capacity_intervals.csv`
- `07_tables/q3_clean_technology_capacity_gain.csv`
- `07_tables/q3_clean_density_effect.csv`
- `07_tables/q3_clean_parameter_sensitivity.csv`
- `07_tables/q3_clean_robustness_samples.csv`
- `07_tables/q3_clean_robustness_summary.csv`
- `07_tables/q3_clean_decision_mapping.csv`
- `06_figures/q3_clean_fig1_technology_capacity_space.png/.svg`
- `06_figures/q3_clean_fig2_capacity_gain_cost_efficiency.png/.svg`
- `06_figures/q3_clean_fig3_parameter_sensitivity.png/.svg`
- `06_figures/q3_clean_fig4_density_effect.png/.svg`
- `06_figures/q3_clean_fig5_robustness.png/.svg`
