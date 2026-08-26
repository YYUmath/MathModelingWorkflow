"""问题四小规模完整联合 MILP 可行性验证（真实任务与真实电力参数）。"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

import run_q4_data_audit as inputs


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT_ROOT / "07_tables" / "q4_small_exact"
DATA_DIR = PROJECT_ROOT / "05_data_processed" / "q4_small_exact"
AUDIT_DIR = PROJECT_ROOT / "09_audit"
REGIONS = ["RegionD", "RegionE"]
START, END = 1344, 1391


def overlap(start: int, duration_h: float, hour: int) -> float:
    return max(0.0, min(hour + 1.0, start + duration_h) - max(float(hour), float(start)))


def choose_tasks(w: pd.DataFrame) -> pd.DataFrame:
    within = w.SourceRegion.isin(REGIONS) & w.ArrivalHour.between(START, END)
    realtime = w[within & w.TaskType.eq("RealTimeInference") & (w.LatestFinishHour <= END)].copy()
    elastic = w[within & w.TaskType.isin(["AITraining", "BatchInference"])].copy()
    elastic["DurationHour"] = elastic.EstimatedDuration_min / 60.0
    elastic = elastic[elastic.ArrivalHour + np.ceil(elastic.DurationHour) <= END]
    # 选取真实到达任务；在验证窗口内以 END 作为更严格的结清边界。
    elastic = (elastic.sort_values(["TaskType", "ArrivalHour", "TaskID"])
                .groupby("TaskType", group_keys=False).head(6))
    chosen = pd.concat([realtime, elastic], ignore_index=True).copy()
    chosen["DurationHour"] = chosen.EstimatedDuration_min / 60.0
    chosen["ValidationLatestFinishHour"] = np.minimum(chosen.LatestFinishHour, END)
    chosen["ValidationDeadlineTightened"] = chosen.LatestFinishHour > END
    if len(chosen) == 0:
        raise RuntimeError("未选到可在验证窗口结清的真实任务")
    return chosen.sort_values(["ArrivalHour", "TaskID"]).reset_index(drop=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=inputs.DEFAULT_DATA_DIR)
    parser.add_argument("--time-limit", type=float, default=90.0)
    args = parser.parse_args()
    for p in (TABLE_DIR, DATA_DIR, AUDIT_DIR):
        p.mkdir(parents=True, exist_ok=True)
    d = inputs.read_inputs(args.data_dir)
    tasks = choose_tasks(d["workload"])
    gpu = d["gpu"].set_index("Region")
    storage = d["storage"].set_index("Region")
    power_map = d["power"].set_index("TaskType")["GPU_Power_MW_per_EquivalentGPU"].to_dict()
    lat = d["latency"].pivot(index="FromRegion", columns="ToRegion", values="NetworkLatency_ms")
    rt = d["region_time"].query("Region in @REGIONS and @START <= Hour <= @END").copy()
    hours = list(range(START, END + 1)); H = len(hours); N = len(REGIONS) * H

    candidates: list[dict[str, object]] = []
    for i, row in tasks.iterrows():
        earliest = int(max(row.ArrivalHour, row.EarliestStartHour))
        latest_start = int(np.floor(float(row.ValidationLatestFinishHour) - float(row.DurationHour)))
        starts = [int(row.ArrivalHour)] if row.TaskType == "RealTimeInference" else list(range(earliest, latest_start + 1))
        for region in REGIONS:
            if float(lat.loc[row.SourceRegion, region]) > float(row.MaxLatency_ms):
                continue
            for start in starts:
                if start < START or start + row.DurationHour > END + 1:
                    continue
                candidates.append({"TaskRow": i, "TaskID": row.TaskID, "Region": region, "Start": start})
        if not any(c["TaskRow"] == i for c in candidates):
            raise RuntimeError(f"任务 {row.TaskID} 在验证窗口无 SLA 可行候选")
    M = len(candidates)
    # x, grid, renewable-direct, renewable-charge, grid-charge, discharge, sell, curtail, soc, battery-mode
    off = 0; X = slice(off, off + M); off += M
    blocks = []
    for _ in range(8): blocks.append(slice(off, off + N)); off += N
    G, U, CR, CG, DIS, SELL, CURT, SOC = blocks
    Z = slice(off, off + N); off += N
    V = off
    lb = np.zeros(V); ub = np.full(V, np.inf); integ = np.zeros(V, dtype=int)
    lb[X], ub[X], integ[X] = 0, 1, 1
    lb[Z], ub[Z], integ[Z] = 0, 1, 1
    c = np.zeros(V)
    rows: list[int] = []; cols: list[int] = []; vals: list[float] = []; low: list[float] = []; high: list[float] = []
    def add(coef: dict[int, float], lo: float, hi: float) -> None:
        row = len(low)
        for j, value in coef.items():
            if value: rows.append(row); cols.append(j); vals.append(value)
        low.append(lo); high.append(hi)
    def q(region: str, hour: int) -> int: return REGIONS.index(region) * H + (hour - START)
    # bounds and objective for energy variables
    for r in REGIONS:
        sp = storage.loc[r]
        for hour in hours:
            j = q(r, hour); tr = rt[(rt.Region == r) & (rt.Hour == hour)].iloc[0]
            ub[G.start+j] = sp.MaxGridImport_MW; ub[U.start+j] = tr.AvailableRenewable_MW
            ub[CR.start+j] = sp.MaxChargePower_MW; ub[CG.start+j] = sp.MaxChargePower_MW
            ub[DIS.start+j] = sp.MaxDischargePower_MW; ub[SELL.start+j] = min(sp.SellLimit_MW, sp.MaxGridExport_MW)
            lb[SOC.start+j] = sp.MinSOC_MWh; ub[SOC.start+j] = sp.StorageCapacity_MWh
            c[G.start+j] = tr.ElectricityPrice_CNY_per_MWh; c[SELL.start+j] = -tr.SellPrice_CNY_per_MWh
    # Each task chooses one candidate.
    for i in tasks.index:
        add({X.start+j: 1 for j, cand in enumerate(candidates) if cand["TaskRow"] == i}, 1, 1)
    # Capacity and energy constraints.
    for r in REGIONS:
        gp, sp = gpu.loc[r], storage.loc[r]
        for hour in hours:
            j = q(r, hour); tr = rt[(rt.Region == r) & (rt.Hour == hour)].iloc[0]
            task_gpu: dict[int, float] = {}; task_power: dict[int, float] = {}
            for h, cand in enumerate(candidates):
                if cand["Region"] != r: continue
                task = tasks.loc[cand["TaskRow"]]; ov = overlap(int(cand["Start"]), float(task.DurationHour), hour)
                if ov:
                    task_gpu[X.start+h] = float(task.GPU_Demand) * ov
                    task_power[X.start+h] = task_gpu[X.start+h] * float(power_map[str(task.TaskType)])
            add(task_gpu, -np.inf, float(gp.Available_GPU))
            add(task_power, -np.inf, float(gp.Max_IT_Power_MW - tr.NonAI_IT_Load_MW))
            add({k: float(gp.PUE) * v for k, v in task_power.items()}, -np.inf, float(gp.Max_Facility_Power_MW - gp.PUE * tr.NonAI_IT_Load_MW))
            # grid + renew direct + discharge - grid charge - PUE*AI = PUE*NonAI
            balance = {G.start+j: 1, U.start+j: 1, DIS.start+j: 1, CG.start+j: -1}
            for k, value in task_power.items(): balance[k] = balance.get(k, 0) - float(gp.PUE) * value
            add(balance, float(gp.PUE * tr.NonAI_IT_Load_MW), float(gp.PUE * tr.NonAI_IT_Load_MW))
            add({U.start+j: 1, CR.start+j: 1, SELL.start+j: 1, CURT.start+j: 1}, float(tr.AvailableRenewable_MW), float(tr.AvailableRenewable_MW))
            soc = {SOC.start+j: 1, CR.start+j: -float(sp.ChargeEfficiency), CG.start+j: -float(sp.ChargeEfficiency), DIS.start+j: 1/float(sp.DischargeEfficiency)}
            if hour == START: rhs = float(sp.InitialSOC_MWh)
            else: soc[SOC.start+q(r, hour-1)] = -1; rhs = 0.0
            add(soc, rhs, rhs)
            add({CR.start+j: 1, CG.start+j: 1, Z.start+j: -float(sp.MaxChargePower_MW)}, -np.inf, 0)
            add({DIS.start+j: 1, Z.start+j: float(sp.MaxDischargePower_MW)}, -np.inf, float(sp.MaxDischargePower_MW))
            add({CG.start+j: 1, G.start+j: -1}, -np.inf, 0)
        # In a truncated test window, require return to initial SOC; this is stricter than retaining an arbitrary terminal state.
        add({SOC.start+q(r, END): 1}, float(sp.InitialSOC_MWh), np.inf)
    A = coo_matrix((vals, (rows, cols)), shape=(len(low), V)).tocsr()
    start_time = time.perf_counter()
    res = milp(c=c, integrality=integ, bounds=Bounds(lb, ub), constraints=LinearConstraint(A, np.array(low), np.array(high)), options={"time_limit": args.time_limit})
    runtime = time.perf_counter() - start_time
    if not res.success:
        raise RuntimeError(f"小规模联合 MILP 未求得可行解：{res.message}")
    x = res.x
    selected = []
    for h, cand in enumerate(candidates):
        if x[X.start+h] > 0.5:
            task = tasks.loc[cand["TaskRow"]]
            selected.append({"TaskID": task.TaskID, "TaskType": task.TaskType, "SourceRegion": task.SourceRegion, "TargetRegion": cand["Region"], "StartHour": cand["Start"], "ArrivalHour": task.ArrivalHour, "FinishHour": cand["Start"] + task.DurationHour, "Latency_ms": float(lat.loc[task.SourceRegion, cand["Region"]]), "MaxLatency_ms": task.MaxLatency_ms})
    ai_power = {(r, hour): 0.0 for r in REGIONS for hour in hours}
    gpu_use = {(r, hour): 0.0 for r in REGIONS for hour in hours}
    for h, cand in enumerate(candidates):
        if x[X.start+h] <= 0.5: continue
        task = tasks.loc[cand["TaskRow"]]
        for hour in hours:
            ov = overlap(int(cand["Start"]), float(task.DurationHour), hour)
            if ov:
                gpu_use[(cand["Region"], hour)] += float(task.GPU_Demand) * ov
                ai_power[(cand["Region"], hour)] += float(task.GPU_Demand) * float(power_map[str(task.TaskType)]) * ov
    ledger = []
    for r in REGIONS:
        for hour in hours:
            j=q(r,hour); tr = rt[(rt.Region == r) & (rt.Hour == hour)].iloc[0]
            total_load = float(gpu.loc[r].PUE) * (float(tr.NonAI_IT_Load_MW) + ai_power[(r, hour)])
            ledger.append({"Region":r,"Hour":hour,"AI_IT_Load_MW":ai_power[(r,hour)],"GPU_Use":gpu_use[(r,hour)],"Total_Load_MW":total_load,"AvailableRenewable_MW":tr.AvailableRenewable_MW,"GridPurchase_MW":x[G.start+j],"UsedRenewable_MW":x[U.start+j],"RenewableCharge_MW":x[CR.start+j],"GridCharge_MW":x[CG.start+j],"DischargePower_MW":x[DIS.start+j],"GridSell_MW":x[SELL.start+j],"Curtailment_MW":x[CURT.start+j],"SOC_MWh":x[SOC.start+j]})
    selected_df, ledger_df = pd.DataFrame(selected), pd.DataFrame(ledger)
    selected_df.to_csv(DATA_DIR / "q4_small_exact_task_schedule.csv", index=False, encoding="utf-8-sig")
    ledger_df.to_csv(DATA_DIR / "q4_small_exact_energy_ledger.csv", index=False, encoding="utf-8-sig")
    tasks.to_csv(TABLE_DIR / "q4_small_exact_selected_tasks.csv", index=False, encoding="utf-8-sig")
    load_residual = ledger_df.GridPurchase_MW + ledger_df.UsedRenewable_MW + ledger_df.DischargePower_MW - ledger_df.Total_Load_MW - ledger_df.GridCharge_MW
    renewable_residual = ledger_df.AvailableRenewable_MW - ledger_df.UsedRenewable_MW - ledger_df.RenewableCharge_MW - ledger_df.GridSell_MW - ledger_df.Curtailment_MW
    audit = {"regions":REGIONS,"hours":[START,END],"task_count":int(len(tasks)),"candidate_count":M,"runtime_s":runtime,"objective_net_cost_CNY":float(res.fun),"mip_gap":float(getattr(res,"mip_gap",np.nan)),"all_tasks_selected":len(selected)==len(tasks),"max_latency_violation_ms":float((selected_df.Latency_ms-selected_df.MaxLatency_ms).max()),"max_finish_minus_validation_deadline_h":float((selected_df.FinishHour-tasks.ValidationLatestFinishHour).max()),"max_abs_load_balance_residual_MW":float(np.abs(load_residual).max()),"max_abs_renewable_balance_residual_MW":float(np.abs(renewable_residual).max()),"max_simultaneous_charge_discharge_MW":float(np.minimum(ledger_df.RenewableCharge_MW+ledger_df.GridCharge_MW,ledger_df.DischargePower_MW).max()),"terminal_soc":{r:float(ledger_df[(ledger_df.Region==r)&(ledger_df.Hour==END)].SOC_MWh.iloc[0]) for r in REGIONS}}
    (AUDIT_DIR / "q4_small_exact_validation.json").write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(audit,ensure_ascii=False,indent=2))

if __name__ == "__main__": main()
