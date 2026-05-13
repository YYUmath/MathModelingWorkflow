# 最小可行模型验证报告

项目：`WZU2026_A_EV_Battery`

脚本：`05_code/feasibility_check.py`

定位：本报告只验证核心模型链能否跑通，不给最终论文结论，不代表最优方案。

## 1. 本次验证包含的函数

- `ecl_limit(CM)`: GB 36980.1--2025 ECL 限值函数。
- `curb_mass(x, xb, L)`: 容量--整备质量函数。
- `certified_consumption(CM)`: 法规认证口径电耗函数。
- `user_consumption(E_cert, rho_s)`: 用户场景电耗函数。
- `driving_range(x, eta, E_use)`: 续航函数。
- `compliance_margin(CM, E_cert)`: 合规裕度函数。

## 2. 演示情景参数

| Parameter | Value | Status |
| --- | --- | --- |
| base_mass | 1800 kg | Problem statement |
| base_consumption | 12.0 kWh/100 km | Problem statement; used as certified-consumption scenario |
| alpha | 6.0 kg/kWh | Scenario value inside problem range 5--7 |
| gamma | 0.6 kWh/100 km per 100 kg | Scenario value inside problem range 0.5--0.7 |
| eta | 0.90 | Scenario assumption, not a problem-stated fact |
| rho_city | 1.00 | Scenario assumption |
| rho_long | 1.15 | Scenario assumption |
| xb | 55, 60, 65 kWh | Required scenario values |
| lightweight packages | 0 kg, 150 kg | 150 kg is a medium package inside problem range 100--200 |
| capacity grid | 40--120 kWh, step 5 kWh | Minimal feasibility search setting |

## 3. 各情景最低可行容量搜索结果

| xb | Package | Scenario | x_min | CM | E_cert | E_use | Range | ECL | Margin | Feasible |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 55 | none | city_commute | 50 | 1770.0 | 11.82 | 11.82 | 380.7 | 13.9 | 2.08 | yes |
| 55 | none | long_trip | 110 | 2130.0 | 13.98 | 16.08 | 615.8 | 15.9 | 1.92 | yes |
| 55 | medium_lightweight | city_commute | 45 | 1590.0 | 10.74 | 10.74 | 377.1 | 12.9 | 2.16 | yes |
| 55 | medium_lightweight | long_trip | 100 | 1920.0 | 12.72 | 14.63 | 615.3 | 14.7 | 1.98 | yes |
| 60 | none | city_commute | 45 | 1710.0 | 11.46 | 11.46 | 353.4 | 13.5 | 2.04 | yes |
| 60 | none | long_trip | 105 | 2070.0 | 13.62 | 15.66 | 603.3 | 15.5 | 1.88 | yes |
| 60 | medium_lightweight | city_commute | 45 | 1560.0 | 10.56 | 10.56 | 383.5 | 12.7 | 2.14 | yes |
| 60 | medium_lightweight | long_trip | 95 | 1860.0 | 12.36 | 14.21 | 601.5 | 14.4 | 2.04 | yes |
| 65 | none | city_commute | 45 | 1680.0 | 11.28 | 11.28 | 359.0 | 13.4 | 2.12 | yes |
| 65 | none | long_trip | 105 | 2040.0 | 13.44 | 15.46 | 611.4 | 15.4 | 1.96 | yes |
| 65 | medium_lightweight | city_commute | 40 | 1500.0 | 10.20 | 10.20 | 352.9 | 12.4 | 2.20 | yes |
| 65 | medium_lightweight | long_trip | 95 | 1830.0 | 12.18 | 14.01 | 610.4 | 14.2 | 2.02 | yes |

## 4. 样例单点检查

固定 `xb=60 kWh`、无轻量化、城市通勤情景，检查容量变化时模型链是否连续输出。

| x | CM | E_cert | E_use | Range | ECL | Margin | Feasible |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 55 | 1770.0 | 11.82 | 11.82 | 418.8 | 13.9 | 2.08 | yes |
| 60 | 1800.0 | 12.00 | 12.00 | 450.0 | 14.0 | 2.00 | yes |
| 65 | 1830.0 | 12.18 | 12.18 | 480.3 | 14.2 | 2.02 | yes |
| 80 | 1920.0 | 12.72 | 12.72 | 566.0 | 14.7 | 1.98 | yes |
| 100 | 2040.0 | 13.44 | 13.44 | 669.6 | 15.4 | 1.96 | yes |

## 5. 运行结论

- 主流程已跑通，核心函数均产生有限数值输出。
- 城市通勤和长途出行情景均能在当前容量网格中找到可行容量。
- 该验证只说明模型链可计算；`eta`、`rho_s`、`x_b`、容量边界仍需后续人工审核或校准。
- 后续正式求解前，应进一步检查 ECL 圆整、车型分类、`M_max` 适用边界以及情景参数合理性。
