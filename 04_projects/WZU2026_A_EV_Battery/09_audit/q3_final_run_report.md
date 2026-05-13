# 第三问最终版代码运行报告

## 基准最优方案

| scenario_label | capacity_kwh | density_wh_per_kg | battery_mass_kg | lightweight_short_label | scenario_range_km | cost_yuan | q3_score |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 城市通勤 | 44.082 | 195.918 | 225.000 | CTC+全铝 | 379.297 | 45265.306 | 0.748 |
| 长途出行 | 99.000 | 200.000 | 495.000 | CTC+全铝 | 624.928 | 89200.000 | 0.780 |

## 技术减重--容量增益

| scenario_label | lightweight_short_label | nominal_lightweight_kg | capacity_min_kwh | lower_bound_gain_kwh | gain_per_10k_yuan |
| --- | --- | --- | --- | --- | --- |
| 城市通勤 | 无轻量化 | 0.000 | 44.571 | 0.000 | nan |
| 城市通勤 | CTP | 100.000 | 41.837 | 2.735 | 5.469 |
| 城市通勤 | CTB | 125.000 | 41.112 | 3.459 | 5.535 |
| 城市通勤 | CTC | 150.000 | 40.500 | 4.071 | 5.429 |
| 城市通勤 | CTC+全铝 | 200.000 | 39.184 | 5.388 | 5.388 |
| 长途出行 | 无轻量化 | 0.000 | 105.612 | 0.000 | nan |
| 长途出行 | CTP | 100.000 | 98.990 | 6.622 | 13.245 |
| 长途出行 | CTB | 125.000 | 97.408 | 8.204 | 13.127 |
| 长途出行 | CTC | 150.000 | 95.878 | 9.735 | 12.980 |
| 长途出行 | CTC+全铝 | 200.000 | 92.490 | 13.122 | 13.122 |

## 参数敏感性

| scenario_label | parameter_label | capacity_sensitivity | cost_sensitivity | floor_sensitivity | aggregate_sensitivity | switch_flag |
| --- | --- | --- | --- | --- | --- | --- |
| 城市通勤 | 能量密度技术水平 | -0.051 | -0.039 | 0.000 | 0.030 | False |
| 长途出行 | 能量密度技术水平 | -0.030 | -0.027 | -0.009 | 0.022 | False |
| 城市通勤 | 轻量化减重幅度 | -0.095 | 0.147 | -0.141 | 0.128 | False |
| 长途出行 | 轻量化减重幅度 | -0.001 | 0.112 | -0.142 | 0.085 | False |
| 城市通勤 | 电池单价 | 0.000 | 0.779 | 0.000 | 0.260 | False |
| 长途出行 | 电池单价 | 0.000 | 0.888 | 0.000 | 0.296 | False |
| 城市通勤 | 轻量化成本系数 | 0.000 | 0.221 | 0.000 | 0.074 | False |
| 长途出行 | 轻量化成本系数 | 0.000 | 0.112 | 0.000 | 0.037 | False |
| 城市通勤 | 电耗限值标准系数 | 0.000 | 0.000 | 0.000 | 0.000 | False |
| 长途出行 | 电耗限值标准系数 | 0.000 | 0.000 | 0.000 | 0.000 | False |

## 鲁棒性摘要

| scenario | scenario_label | n_samples | feasible_rate | capacity_mean_kwh | capacity_q05_kwh | capacity_q50_kwh | capacity_q95_kwh | cost_mean_yuan | modal_package | modal_package_frequency |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| city | 城市通勤 | 160 | 1.000 | 43.755 | 42.708 | 43.709 | 44.774 | 45454.614 | CTC+全铝 | 1.000 |
| long | 长途出行 | 160 | 1.000 | 97.792 | 95.623 | 97.839 | 99.736 | 89045.905 | CTC+全铝 | 1.000 |

## 图件

- `q3_final_fig1_capacity_floor_gain.png/.svg`
- `q3_final_fig2_gain_efficiency.png/.svg`
- `q3_final_fig3_sensitivity_heatmap.png/.svg`
- `q3_final_fig4_density_response.png/.svg`
- `q3_final_fig5_robustness.png/.svg`
