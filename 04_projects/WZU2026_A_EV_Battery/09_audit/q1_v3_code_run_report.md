# 问题一代码运行报告

运行脚本：`05_code/q1_v3_solver.py`

主要输出表：

- `07_tables/q1_v3_policy_feasible_candidates.csv`
- `07_tables/q1_v3_scenario_feasible_candidates.csv`
- `07_tables/q1_v3_pareto_city.csv`
- `07_tables/q1_v3_pareto_long.csv`
- `07_tables/q1_v3_recommended_capacity.csv`
- `09_audit/q1_v3_recommended_capacity_summary.md`

主要输出图：

- `06_figures/q1_v3_fig1_gb_compliance_boundary.png/.svg`
- `06_figures/q1_v3_fig2_coupling_heatmap.png/.svg`
- `06_figures/q1_v3_fig3_scenario_pareto.png/.svg`
- `06_figures/q1_v3_fig4_recommended_capacity.png/.svg`

重要假设与参数：

- `e_b` 取值范围由 `5--7 kg/kWh` 折算得到：[142.86, 200.00] Wh/kg。
- 轻量化水平采用包级情景：0、100、150、200 kg。
- 城市通勤场景修正系数 `rho_city=1.00`，长途出行场景修正系数 `rho_long=1.15`。
- 推荐方案综合评分权重：{'h_cost': 0.45, 'h_range': 0.25, 'H': 0.3}。
