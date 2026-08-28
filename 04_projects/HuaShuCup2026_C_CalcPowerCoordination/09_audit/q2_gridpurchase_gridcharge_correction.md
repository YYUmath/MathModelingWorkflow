# 问题二：GridPurchase 与 GridCharge 拆分修正记录

## 判定

该问题真实存在。附件一的字段/约束口径规定：

\[
\texttt{GridPurchase}=\text{供负荷购电}+\texttt{GridCharge},
\]

并规定成本和碳排按总 `GridPurchase` 计算。问题二固定储能充放电与储能充电来源，故 `GridCharge` 不应因 AI 任务移出而减少。

## 修正

令

\[
\bar G^{L}_{rt}=\texttt{GridPurchase}_{rt}-\texttt{GridCharge}_{rt},
\]

则负设施负荷增量的可抵扣购电量由原先的 `GridPurchase` 改为 `\bar G^L`：

\[
\beta_{rt}=\min\{[-\Delta_{rt}]_+,\bar G^{L}_{rt}\}.
\]

总购电仍使用

\[
e_{rt}=\bar G_{rt}+[\Delta_{rt}]_+-\alpha_{rt}-\beta_{rt},
\]

因此固定的 `GridCharge` 被保留，成本、碳排和能量守恒仍按总购电口径计算。

## 数据与回归验证

- 官方数据中 `GridPurchase_MW-GridCharge_MW` 的最小值为 `0` MW，未出现负值，拆分可行。
- 已重跑 `run_q2_data_audit.py`、`run_q2_small_exact_validation.py`、`run_q2_capacity_feasible_baseline.py` 和 `run_q2_full_carbon_heuristic.py`。
- 全量方案的 GPU、IT、设施功率最大超限均仅为浮点舍入量级（小于 `3e-12`）；能源平衡最大残差为 `2e-4` MW，来自附件小数精度。
- 本次已接受的局部移动没有触发“减载超过供负荷购电”的边界，故汇总指标与修正前一致；这不影响修正的必要性，修正保证了其他候选或后续前沿情景下不会错误改变固定储能购电。
