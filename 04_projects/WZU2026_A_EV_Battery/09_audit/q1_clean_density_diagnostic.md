# 能量密度退化诊断

本诊断用于检查结果是否仍表现为“电池能量密度越大越好”。若推荐方案总是落在
能量密度上界 200.000 Wh/kg，说明综合裕度或报告规则仍可能不足。

| set_name | n | upper_density_share | mean_density | max_density | recommended_at_upper_density |
| --- | --- | --- | --- | --- | --- |
| policy_feasible | 13572 | 0.0345 | 171.4286 | 200.0000 | False |
| city_feasible | 11975 | 0.0366 | 172.1977 | 200.0000 | False |
| city_pareto | 3091 | 0.0236 | 178.3565 | 200.0000 | False |
| long_feasible | 4073 | 0.0521 | 177.8507 | 200.0000 | False |
| long_pareto | 434 | 0.1129 | 187.5200 | 200.0000 | False |

结论：推荐方案是否落在能量密度上界见 `recommended_at_upper_density` 字段；若为 False，
说明当前综合合规裕度中的可用电量、热管理与耐久性代理已经对高密度方案形成温和惩罚，
但该惩罚没有被设置成硬约束或主导边界。
