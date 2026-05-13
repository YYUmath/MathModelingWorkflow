# 优化求解代码运行报告

项目：`WZU2026_A_EV_Battery`

脚本：`05_code/optimized_solver.py`

定位：本报告记录正式求解脚本主流程运行结果。结果仍依赖情景参数，不是未经人工审核的最终论文结论。

## 1. 参考文件状态

- 用户列出的参考文件均存在。

## 2. 参数边界说明

- `CM_b=1800 kg`、`E_b=12.0 kWh/100 km`、`alpha in [5,7]`、`gamma in [0.5,0.7]`、成本参数来自题面整理。
- `x_b=55,60,65 kWh`、`eta`、`rho_city`、`rho_long` 是情景参数。
- 轻量化技术包采用 0/100/150/200 kg 的情景减重；题面只给 100--200 kg 总减重范围，未拆分 CTP、CTB、CTC、全铝车身单项贡献。
- 默认按普通车型口径计算 ECL，未擅自触发 1.03 或 1.20 修正。

## 3. 主要输出表格

- `07_tables\optimized_all_designs.csv`
- `07_tables\capacity_intervals.csv`
- `07_tables\combined_designs.csv`
- `07_tables\best_combined_by_xb.csv`
- `07_tables\pareto_front_xb60.csv`
- `07_tables\sensitivity_analysis.csv`
- `07_tables\robustness_samples.csv`
- `07_tables\robustness_summary.csv`

## 4. 主要输出图表

- `06_figures\ecl_curve.png`
- `06_figures\capacity_interval_summary.png`
- `06_figures\pareto_cost_compliance.png`
- `06_figures\sensitivity_cost_tornado.png`
- `06_figures\robustness_best_capacity_hist.png`

## 5. 成本最低的代表性组合结果

| xb | combo | x | cost | range_margin | compliance_margin |
| --- | --- | --- | --- | --- | --- |
| 55.00 | CTP+CTB_mid_100kg | 100.00 | 85000.00 | 1.08 | 1.98 |
| 60.00 | CTP+CTB_mid_100kg | 98.00 | 83400.00 | 0.69 | 1.93 |
| 65.00 | CTP+CTB_mid_100kg | 96.00 | 81800.00 | 0.28 | 1.98 |

## 6. Pareto 前沿样例

| xb | combo | x | cost | range_margin | compliance_margin |
| --- | --- | --- | --- | --- | --- |
| 60.00 | CTP+CTB_mid_100kg | 98.00 | 83400.00 | 0.69 | 1.93 |
| 60.00 | CTP+CTB+CTC_high_150kg | 95.00 | 83500.00 | 1.52 | 2.04 |
| 60.00 | CTP+CTB+CTC+aluminum_body_full_200kg | 92.00 | 83600.00 | 2.41 | 2.05 |
| 60.00 | none | 105.00 | 84000.00 | 3.33 | 1.88 |
| 60.00 | CTP+CTB_mid_100kg | 99.00 | 84200.00 | 5.11 | 2.00 |
| 60.00 | CTP+CTB+CTC_high_150kg | 96.00 | 84300.00 | 6.09 | 2.00 |
| 60.00 | CTP+CTB+CTC+aluminum_body_full_200kg | 93.00 | 84400.00 | 7.13 | 2.01 |
| 60.00 | none | 106.00 | 84800.00 | 7.47 | 1.94 |

## 7. 鲁棒性抽样摘要

| Metric | Value |
| --- | --- |
| samples | 300 |
| feasible_samples | 300 |
| feasible_rate | 1.00 |
| mean_best_capacity | 97.18 |
| min_best_capacity | 78.00 |
| max_best_capacity | 121.00 |
| mean_best_cost | 83285.41 |

## 8. 运行结论

- 主流程已跑通，生成了容量区间、技术组合比较、Pareto、敏感性和鲁棒性输出。
- 当前结果可用于人工审核模型方向和结果形态。
- 进入论文结果前，仍需人工确认 `eta`、`rho_s`、`x_b`、轻量化技术包情景和车型分类边界。
