# 附录 B 关键程序

## B.1 使用说明

本文程序以赛题附件数据为唯一原始输入，完整源程序置于提交材料的 `05_code/` 文件夹。受论文篇幅限制，本附录仅列示主入口及四问的关键计算函数；省略部分均为数据读入、结果导出和绘图等辅助代码，不影响模型、约束和求解逻辑的识别。程序运行后生成的图、表分别保存在 `06_figures/`、`07_tables/` 和 `09_audit/` 文件夹。

下列每个实际提交的 AI 辅助代码文件均在文件首部保留如下说明；若最终平台记录的模型信息不同，应统一改为实际信息。

```python
# 本程序及代码是在 AI 工具辅助下完成的。
# AI 工具名称：Codex；版本/型号：GPT-5；开发机构/公司：OpenAI；版本发布日期：2025-08-07。
```

## B.2 总运行入口（`run_all.py`）

```python
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

PROJECT_CODE_DIR = Path(__file__).resolve().parent


def main() -> None:
    parser = argparse.ArgumentParser(
        description="华数杯2026 C题问题一至四及统一稳定性检验可复现流程"
    )
    parser.add_argument("--data-dir", type=Path, default=None)
    parser.add_argument("--milp-time-limit", type=float, default=180.0)
    parser.add_argument("--question", choices=["q1", "q2", "q3", "q4", "all"],
                        default="all")
    args = parser.parse_args()

    q1_steps = ["run_q1_forecast_eda.py", "run_q1_periodicity_analysis.py",
                "run_q1_prescreened_model_selection.py", "run_q1_formal.py"]
    q2_steps = ["run_q2_data_audit.py", "run_q2_small_exact_validation.py",
                "run_q2_capacity_feasible_baseline.py", "run_q2_full_carbon_heuristic.py",
                "run_q2_epsilon_alns_frontier.py", "run_q2_output_report.py",
                "run_q2_mechanism_visuals.py"]
    q3_steps = ["run_q3_data_audit.py", "run_q3_storage_optimization.py",
                "run_q3_visuals.py"]
    q4_steps = ["run_q4_data_audit.py", "run_q4_small_exact_validation.py",
                "run_q4_joint_coordinator.py", "run_q4_scenarios.py",
                "run_q4_visuals.py", "run_q4_output_completion.py"]
    stability_steps = ["run_q1_stability_analysis.py",
                       "run_optimization_stability_analysis.py"]

    steps = ([] if args.question not in {"q1", "all"} else q1_steps) \
          + ([] if args.question not in {"q2", "all"} else q2_steps) \
          + ([] if args.question not in {"q3", "all"} else q3_steps) \
          + ([] if args.question not in {"q4", "all"} else q4_steps) \
          + ([] if args.question != "all" else stability_steps)
    for script_name in steps:
        command = [sys.executable, str(PROJECT_CODE_DIR / script_name)]
        if args.data_dir is not None and script_name not in stability_steps:
            command += ["--data-dir", str(args.data_dir)]
        if script_name == "run_q1_formal.py":
            command += ["--milp-time-limit", str(args.milp_time_limit)]
        subprocess.run(command, check=True)


if __name__ == "__main__":
    main()
```

## B.3 问题一：延迟敏感基础调度（`q1_delay_sensitive_dispatch.py`）

```python
def solve_delay_sensitive_dispatch(data: dict[str, pd.DataFrame],
                                   time_limit_per_stage: float = 180.0):
    """先回放历史任务，再对最后 24 小时按时延敏感度进行分级调度。"""
    workload = data["workload"].copy()
    prior_tasks = workload[workload["ArrivalHour"] < HORIZON_START].copy()
    final_tasks = workload[workload["ArrivalHour"] >= HORIZON_START].copy()

    dispatcher = DelaySensitiveReplayScheduler(
        data, prior_tasks, load_shift_low=False,
        solution_phase="HistoricalChronologicalReplay"
    )
    _, prior_failures = dispatcher.run()
    if not prior_failures.empty:
        raise RuntimeError(f"历史边界回放失败任务数: {len(prior_failures)}")

    final_tasks["DurationHour"] = final_tasks["EstimatedDuration_min"] / 60.0
    final_tasks["Earliest"] = final_tasks[["ArrivalHour", "EarliestStartHour"]].max(axis=1)
    final_tasks["SlackHour"] = (
        np.minimum(final_tasks["LatestFinishHour"], HORIZON_END_EXCLUSIVE)
        - final_tasks["Earliest"] - final_tasks["DurationHour"]
    )
    final_tasks["GPUHour"] = final_tasks["GPU_Demand"] * final_tasks["DurationHour"]
    final_tasks["SensitivityRank"] = final_tasks["DelaySensitivity"].map(SENSITIVITY_ORDER)
    final_tasks = final_tasks.sort_values(
        ["SensitivityRank", "SlackHour", "GPUHour", "ArrivalHour", "TaskID"],
        ascending=[True, True, False, True, True]
    )

    dispatcher.load_shift_low = True
    dispatcher.solution_phase = "FinalSensitivityAwareDispatch"
    for _, row in final_tasks.iterrows():
        dispatcher.place_one(row)
    if dispatcher.failures:
        raise RuntimeError(f"基础分级调度失败任务数: {len(dispatcher.failures)}")
    schedule = schedule_to_frame(workload, dispatcher.placements)
    region_hour = build_region_hour_table(data, schedule)
    return schedule, region_hour
```

## B.4 问题二：碳感知调度的能源账本（`q2_carbon_scheduler.py`）

```python
def evaluate_energy(ai_load: np.ndarray, context: Q2Context) -> dict:
    """计算调度后成本、碳排和新能源利用率，并检验能量平衡。"""
    facility = context.pue[:, None] * (context.non_ai + ai_load)
    delta = facility - context.total_facility_base
    positive, negative = np.maximum(delta, 0.0), np.maximum(-delta, 0.0)
    alpha = np.minimum(positive, context.curtailment_base)

    # GridPurchase = 供负荷购电 + GridCharge；固定 GridCharge 不因任务迁移而减少。
    grid_load_base = context.grid_purchase_base - context.grid_charge_base
    if np.min(grid_load_base) < -TOL:
        raise ValueError("附件出现 GridCharge 大于 GridPurchase，无法拆分供负荷购电")
    beta = np.minimum(negative, np.maximum(grid_load_base, 0.0))
    gamma = negative - beta
    used = context.used_renewable_base + alpha - gamma
    curtailment = context.curtailment_base - alpha + gamma
    grid = context.grid_purchase_base + positive - alpha - beta
    residual = (grid + context.available_renewable + context.discharge_power_base
                - (facility + context.charge_power_base + context.grid_sell_base
                   + curtailment))
    cost = float(np.sum(grid * context.price - context.grid_sell_base * context.sell_price))
    carbon = float(np.sum(grid * context.carbon_intensity))
    renewable_utilization = float(np.sum(used + context.renewable_charge_base
                                          + context.grid_sell_base)
                                  / np.sum(context.available_renewable))
    return {"facility": facility, "grid_purchase": grid,
            "cost": cost, "carbon": carbon,
            "renewable_utilization": renewable_utilization,
            "energy_residual": residual}
```

## B.5 问题三：储能 SOC 和功率约束构造（`run_q3_storage_optimization.py`）

```python
def objective_coefficients(idx: Index, df: pd.DataFrame, objective: str,
                           weights: dict[str, float] | None = None) -> np.ndarray:
    p = df["ElectricityPrice_CNY_per_MWh"].to_numpy(float)
    sell_p = df["SellPrice_CNY_per_MWh"].to_numpy(float)
    carbon = df["CarbonIntensity_tCO2_per_MWh"].to_numpy(float)
    c = np.zeros(idx.total)
    if objective == "cost":
        c[idx.grid], c[idx.sell] = p, -sell_p
    elif objective == "carbon":
        c[idx.grid] = carbon
    elif objective == "peak":
        c[idx.peak] = 1.0
    elif objective == "volatility":
        c[idx.variation] = 1.0
    elif objective == "balanced":
        c[idx.grid] += weights["Cost_CNY"] * p + weights["Carbon_tCO2"] * carbon
        c[idx.sell] += -weights["Cost_CNY"] * sell_p
        c[idx.peak] += weights["SumRegionalPeak_MW"]
        c[idx.variation] += weights["SumRegionalVariation_MWh"]
    return c

# 对每个区域和小时 t，在 make_problem 中加入：
# G_t + U_t + D_t = L_t + C_t^G;
# U_t + C_t^R + S_t + Curt_t = R_t;
# SOC_t = SOC_{t-1}+eta_c(C_t^R+C_t^G)-D_t/eta_d;
# C_t^R+C_t^G <= P_c^max,  MinSOC <= SOC_t <= Capacity,
# SOC_T >= InitialSOC。
```

## B.6 问题四：任务—储能联合协调的两阶段能源求解（`run_q4_joint_coordinator.py`）

```python
def energy_solution(ai: np.ndarray, c: Context,
                    carbon_weight: float = 0.0) -> tuple[pd.DataFrame, np.ndarray]:
    """给定 AI IT 负荷，逐区域求能源 LP，并返回负荷边际价值。"""
    rows, marginal = [], np.zeros((len(c.regions), HOURS))
    for r, region in enumerate(c.regions):
        s, n = c.storage.loc[region], HOURS
        G, U, CR, CG, DIS, SELL, CURT, SOC = [slice(k*n, (k+1)*n) for k in range(8)]
        facility = c.pue[r] * (c.non_ai[r] + ai[r])
        obj = np.zeros(8*n)
        obj[G] = c.price[r] + carbon_weight * c.carbon[r]
        obj[SELL] = -c.sell_price[r]

        # 构造购电—新能源—储能能量平衡与 SOC 递推约束。
        aeq, beq = lil_matrix((3*n, 8*n), dtype=float), np.zeros(3*n)
        eta_c, eta_d = float(s.ChargeEfficiency), float(s.DischargeEfficiency)
        for t in range(n):
            aeq[t, G.start+t] = 1; aeq[t, U.start+t] = 1
            aeq[t, DIS.start+t] = 1; aeq[t, CG.start+t] = -1
            beq[t] = facility[t]
            aeq[n+t, U.start+t] = 1; aeq[n+t, CR.start+t] = 1
            aeq[n+t, SELL.start+t] = 1; aeq[n+t, CURT.start+t] = 1
            beq[n+t] = c.renewable[r, t]
            aeq[2*n+t, SOC.start+t] = 1
            if t:
                aeq[2*n+t, SOC.start+t-1] = -1
            else:
                beq[2*n+t] = float(s.InitialSOC_MWh)
            aeq[2*n+t, CR.start+t] = -eta_c
            aeq[2*n+t, CG.start+t] = -eta_c
            aeq[2*n+t, DIS.start+t] = 1 / eta_d

        # 第一阶段最小化成本/碳；第二阶段锁定最优值后最小化吞吐，消除循环充放电。
        first = linprog(obj, A_eq=aeq.tocsr(), b_eq=beq, bounds=bounds,
                        method="highs")
        lock_tol = max(1e-5, abs(float(first.fun)) * 1e-9)
        second = linprog(throughput, A_ub=locked,
                         b_ub=np.r_[bub, float(first.fun) + lock_tol],
                         A_eq=aeq.tocsr(), b_eq=beq, bounds=bounds,
                         method="highs")
        marginal[r] = np.maximum(np.asarray(first.eqlin.marginals[:n]), 0.0)
        rows.append(build_energy_ledger(region, second.x, facility, marginal[r]))
    return pd.concat(rows, ignore_index=True), marginal
```

## B.7 复现命令

```powershell
& 'C:\Users\ycy78\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' `
  'D:\MathModelingWorkflow\04_projects\HuaShuCup2026_C_CalcPowerCoordination\05_code\run_all.py'
```

运行前应安装 `numpy`、`pandas`、`scipy`、`matplotlib`、`scikit-learn`、`lightgbm` 和 `xgboost` 等实际使用的依赖；最终提交包应同时包含完整代码、依赖说明、原始附件数据目录结构说明和输出文件清单。
