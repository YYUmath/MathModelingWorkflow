# Q2 代理模型预测效果真实性压力测试

## 核心判断

- 当前极低误差主要说明附件数据在给定全因子设计域内高度规则，不代表真实制造、工况扰动或设计域外预测同样精确。
- 随机交叉验证属于域内插值，测试点通常被相邻网格训练点包围，因此会给出偏乐观但并非错误的结果。
- 完整参数层和角落块留出更接近新结构预测；应以这些结果界定代理模型的可信使用范围。

## 完整参数层留出 NRMSE 汇总

| target | holdout_type | mean | max |
| --- | --- | --- | --- |
| pressure_drop | boundary_extrapolation | 0.258882 | 0.562353 |
| pressure_drop | internal_layer_interpolation | 0.0263979 | 0.0661165 |
| temperature_nonuniformity | boundary_extrapolation | 0.569904 | 2.66301 |
| temperature_nonuniformity | internal_layer_interpolation | 0.0504223 | 0.120055 |
| thermal_resistance | boundary_extrapolation | 0.621166 | 2.71503 |
| thermal_resistance | internal_layer_interpolation | 0.0480304 | 0.0991892 |

## 角落块留出 NRMSE

| target | held_block | test_count | nrmse | r2 |
| --- | --- | --- | --- | --- |
| thermal_resistance | high_a_high_b | 20 | 2.66285e-05 | 1 |
| thermal_resistance | high_a_high_n | 16 | 1.42196e-05 | 1 |
| thermal_resistance | high_b_high_n | 16 | 6.54124e-06 | 1 |
| thermal_resistance | high_all | 8 | 6.97831e-06 | 1 |
| pressure_drop | high_a_high_b | 20 | 0.0101691 | 0.997579 |
| pressure_drop | high_a_high_n | 16 | 0.00853353 | 0.998681 |
| pressure_drop | high_b_high_n | 16 | 0.0073843 | 0.998644 |
| pressure_drop | high_all | 8 | 0.00504473 | 0.999323 |
| temperature_nonuniformity | high_a_high_b | 20 | 0.00821456 | 0.999215 |
| temperature_nonuniformity | high_a_high_n | 16 | 0.00793777 | 0.998161 |
| temperature_nonuniformity | high_b_high_n | 16 | 0.00742292 | 0.997757 |
| temperature_nonuniformity | high_all | 8 | 0.00901701 | 0.998053 |

## 全内部参数层留出下的候选模型比较

| target | model | nrmse | r2 | mae |
| --- | --- | --- | --- | --- |
| thermal_resistance | poly2 | 0.089299 | 0.747882 | 0.00376349 |
| thermal_resistance | poly3_ridge | 0.0672951 | 0.856822 | 0.00272437 |
| thermal_resistance | rbf_g0.1_r0.0001 | 0.06383 | 0.871187 | 0.00290602 |
| thermal_resistance | rbf_g0.1_r0.001 | 0.0693731 | 0.847843 | 0.00303534 |
| thermal_resistance | rbf_g0.1_r0.01 | 0.103913 | 0.658613 | 0.0043886 |
| thermal_resistance | rbf_g0.3_r0.0001 | 0.315116 | -2.13944 | 0.0129649 |
| thermal_resistance | rbf_g0.3_r0.001 | 0.31264 | -2.09028 | 0.0128646 |
| thermal_resistance | rbf_g0.3_r0.01 | 0.2979 | -1.80576 | 0.0124161 |
| thermal_resistance | rbf_g1.0_r0.0001 | 2.00681 | -126.328 | 0.0902175 |
| thermal_resistance | rbf_g1.0_r0.001 | 2.00757 | -126.424 | 0.090169 |
| thermal_resistance | rbf_g1.0_r0.01 | 2.01587 | -127.48 | 0.0896993 |
| pressure_drop | poly2 | 0.0272057 | 0.97796 | 0.00277249 |
| pressure_drop | poly3_ridge | 0.0368409 | 0.959583 | 0.00347981 |
| pressure_drop | rbf_g0.1_r0.0001 | 0.0229361 | 0.984335 | 0.00244124 |
| pressure_drop | rbf_g0.1_r0.001 | 0.0231906 | 0.983985 | 0.00246605 |
| pressure_drop | rbf_g0.1_r0.01 | 0.0268307 | 0.978563 | 0.00280886 |
| pressure_drop | rbf_g0.3_r0.0001 | 0.0391061 | 0.95446 | 0.00452115 |
| pressure_drop | rbf_g0.3_r0.001 | 0.0389365 | 0.954854 | 0.00450924 |
| pressure_drop | rbf_g0.3_r0.01 | 0.0385909 | 0.955652 | 0.00442406 |
| pressure_drop | rbf_g1.0_r0.0001 | 0.113384 | 0.617171 | 0.0117983 |
| pressure_drop | rbf_g1.0_r0.001 | 0.113438 | 0.616806 | 0.0117912 |
| pressure_drop | rbf_g1.0_r0.01 | 0.114046 | 0.612689 | 0.0117234 |
| temperature_nonuniformity | poly2 | 0.161057 | 0.511312 | 0.0100399 |
| temperature_nonuniformity | poly3_ridge | 0.0695459 | 0.90888 | 0.0039932 |
| temperature_nonuniformity | rbf_g0.1_r0.0001 | 0.0984782 | 0.817294 | 0.00668173 |
| temperature_nonuniformity | rbf_g0.1_r0.001 | 0.102734 | 0.801163 | 0.00665382 |
| temperature_nonuniformity | rbf_g0.1_r0.01 | 0.137494 | 0.643844 | 0.00832666 |
| temperature_nonuniformity | rbf_g0.3_r0.0001 | 0.251146 | -0.188294 | 0.0147992 |
| temperature_nonuniformity | rbf_g0.3_r0.001 | 0.249395 | -0.17178 | 0.0147431 |
| temperature_nonuniformity | rbf_g0.3_r0.01 | 0.239745 | -0.0828525 | 0.0146257 |
| temperature_nonuniformity | rbf_g1.0_r0.0001 | 1.48877 | -40.7569 | 0.0957038 |
| temperature_nonuniformity | rbf_g1.0_r0.001 | 1.48932 | -40.7876 | 0.0956497 |
| temperature_nonuniformity | rbf_g1.0_r0.01 | 1.49537 | -41.1278 | 0.0951254 |

## 多项式结构检查

| target | degree | nrmse | r2 | mae |
| --- | --- | --- | --- | --- |
| thermal_resistance | 1 | 0.137438 | 0.5683 | 0.00546732 |
| thermal_resistance | 2 | 0.0777395 | 0.861882 | 0.00319138 |
| thermal_resistance | 3 | 4.6584e-06 | 1 | 2.04476e-07 |
| thermal_resistance | 4 | 4.39194e-06 | 1 | 1.90206e-07 |
| pressure_drop | 1 | 0.0881534 | 0.836199 | 0.00919563 |
| pressure_drop | 2 | 0.0210942 | 0.990621 | 0.00218165 |
| pressure_drop | 3 | 0.00321422 | 0.999782 | 0.000163624 |
| pressure_drop | 4 | 0.0028925 | 0.999824 | 0.000183676 |
| temperature_nonuniformity | 1 | 0.191206 | 0.375479 | 0.0115504 |
| temperature_nonuniformity | 2 | 0.110826 | 0.790189 | 0.00676621 |
| temperature_nonuniformity | 3 | 0.00320334 | 0.999825 | 0.000111916 |
| temperature_nonuniformity | 4 | 0.00305143 | 0.999841 | 0.000111415 |

## 使用边界

1. 可将重复交叉验证结果表述为附件设计域内插值精度。
2. 不应将其表述为真实芯片实验预测精度或设计域外泛化精度。
3. 奇数排数、边界附近和结构扰动场景应携带更严格验证误差或额外安全裕度。