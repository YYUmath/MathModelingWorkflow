"""问题二共用计算内核：任务占用、固定基准能源状态下的边际结算与小样本候选生成。

本模块不读取 ``storage_information.xlsx``。储能充放电和外送均固定为
``region_time_data.xlsx`` 中的基准状态；唯一改变的是任务调度形成的 AI IT 负荷。
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Iterable

import numpy as np
import pandas as pd


HORIZON = 2406
TOL = 1e-7


@dataclass(frozen=True)
class ScheduleOption:
    """一个任务的不可抢占候选安排。"""

    region: str
    start: int
    latency_ms: float


@dataclass
class Q2Context:
    """问题二在 0--2405 小时上的统一数据口径。"""

    regions: list[str]
    region_index: dict[str, int]
    pue: np.ndarray
    max_gpu: np.ndarray
    max_it: np.ndarray
    max_facility: np.ndarray
    non_ai: np.ndarray
    total_facility_base: np.ndarray
    used_renewable_base: np.ndarray
    curtailment_base: np.ndarray
    grid_purchase_base: np.ndarray
    grid_charge_base: np.ndarray
    renewable_charge_base: np.ndarray
    grid_sell_base: np.ndarray
    charge_power_base: np.ndarray
    discharge_power_base: np.ndarray
    available_renewable: np.ndarray
    price: np.ndarray
    sell_price: np.ndarray
    carbon_intensity: np.ndarray
    power_by_type: dict[str, float]
    latency: dict[tuple[str, str], float]


def build_context(data: dict[str, pd.DataFrame]) -> Q2Context:
    """将五份问题二输入表转为固定的区域--小时数组。"""

    gpu = data["gpu"].copy()
    regions = sorted(gpu["Region"].astype(str).unique())
    region_index = {region: index for index, region in enumerate(regions)}
    rt = data["region_time"].copy()
    rt = rt[(rt["Hour"] >= 0) & (rt["Hour"] < HORIZON)].copy()
    if len(rt) != len(regions) * HORIZON:
        raise ValueError("问题二必须具有完整的 6×2406 区域--小时数据")

    def matrix(column: str) -> np.ndarray:
        pivot = rt.pivot(index="Region", columns="Hour", values=column)
        pivot.index = pivot.index.astype(str)
        pivot = pivot.reindex(index=regions, columns=range(HORIZON))
        if pivot.isna().any().any():
            raise ValueError(f"区域时序字段 {column} 存在缺失")
        return pivot.to_numpy(dtype=float)

    gpu_index = gpu.assign(Region=gpu["Region"].astype(str)).set_index("Region").reindex(regions)
    power_by_type = (
        data["power"].set_index("TaskType")["GPU_Power_MW_per_EquivalentGPU"].astype(float).to_dict()
    )
    latency = {
        (str(row.FromRegion), str(row.ToRegion)): float(row.NetworkLatency_ms)
        for row in data["latency"].itertuples(index=False)
    }
    return Q2Context(
        regions=regions,
        region_index=region_index,
        pue=gpu_index["PUE"].to_numpy(dtype=float),
        max_gpu=gpu_index["Available_GPU"].to_numpy(dtype=float),
        max_it=gpu_index["Max_IT_Power_MW"].to_numpy(dtype=float),
        max_facility=gpu_index["Max_Facility_Power_MW"].to_numpy(dtype=float),
        non_ai=matrix("NonAI_IT_Load_MW"),
        total_facility_base=matrix("Total_Load_MW"),
        used_renewable_base=matrix("UsedRenewable_MW"),
        curtailment_base=matrix("Curtailment_MW"),
        grid_purchase_base=matrix("GridPurchase_MW"),
        grid_charge_base=matrix("GridCharge_MW"),
        renewable_charge_base=matrix("RenewableCharge_MW"),
        grid_sell_base=matrix("GridSell_MW"),
        charge_power_base=matrix("ChargePower_MW"),
        discharge_power_base=matrix("DischargePower_MW"),
        available_renewable=matrix("AvailableRenewable_MW"),
        price=matrix("ElectricityPrice_CNY_per_MWh"),
        sell_price=matrix("SellPrice_CNY_per_MWh"),
        carbon_intensity=matrix("CarbonIntensity_tCO2_per_MWh"),
        power_by_type=power_by_type,
        latency=latency,
    )


def task_overlaps(row: pd.Series, start: int) -> list[tuple[int, float]]:
    """返回连续、不可抢占任务在各整点小时的实际重叠时长。"""

    duration = float(row["EstimatedDuration_min"]) / 60.0
    end = float(start) + duration
    result: list[tuple[int, float]] = []
    for hour in range(max(0, int(math.floor(start))), min(HORIZON - 1, int(math.ceil(end) - 1)) + 1):
        overlap = max(0.0, min(end, hour + 1.0) - max(float(start), float(hour)))
        if overlap > 0.0:
            result.append((hour, overlap))
    return result


def source_option(row: pd.Series, context: Q2Context) -> ScheduleOption:
    source = str(row["SourceRegion"])
    arrival = float(row["ArrivalHour"])
    if abs(arrival - round(arrival)) > TOL:
        raise ValueError("附件中的到达时刻应为整数小时，无法构造基准安排")
    return ScheduleOption(source, int(round(arrival)), context.latency[(source, source)])


def add_option_load(
    gpu_load: np.ndarray,
    ai_load: np.ndarray,
    row: pd.Series,
    option: ScheduleOption,
    context: Q2Context,
    sign: float = 1.0,
) -> None:
    """原地加入或移除一个候选安排的 GPU 与 AI IT 负荷。"""

    r = context.region_index[option.region]
    gpu = float(row["GPU_Demand"])
    power = context.power_by_type[str(row["TaskType"])]
    for hour, overlap in task_overlaps(row, option.start):
        gpu_load[r, hour] += sign * gpu * overlap
        ai_load[r, hour] += sign * gpu * power * overlap


def reconstruct_source_baseline(
    workload: pd.DataFrame, context: Q2Context
) -> tuple[np.ndarray, np.ndarray]:
    """由任务表重构“源区域、到达即运行”的基准算力和 AI IT 负荷。"""

    gpu_load = np.zeros((len(context.regions), HORIZON), dtype=float)
    ai_load = np.zeros_like(gpu_load)
    for _, row in workload.iterrows():
        add_option_load(gpu_load, ai_load, row, source_option(row, context), context)
    return gpu_load, ai_load


def evaluate_energy(ai_load: np.ndarray, context: Q2Context) -> dict[str, np.ndarray | float | bool]:
    """按“基准保持的边际结算”计算成本、碳和新能源消纳。

    对正负荷增量，分别优先消纳原弃电、减少原购电；函数同时给出逐时
    能量恒等式残差和非负性检查，不能用来绕过这些物理账本约束。
    """

    facility = context.pue[:, None] * (context.non_ai + ai_load)
    delta = facility - context.total_facility_base
    positive = np.maximum(delta, 0.0)
    negative = np.maximum(-delta, 0.0)
    alpha = np.minimum(positive, context.curtailment_base)
    # GridPurchase = 供负荷购电 + GridCharge。问题二固定储能充电，因而
    # 负荷下降只能先减少前一部分，绝不能挤占固定的 GridCharge。
    grid_load_base = context.grid_purchase_base - context.grid_charge_base
    if np.min(grid_load_base) < -TOL:
        raise ValueError("附件出现 GridCharge 大于 GridPurchase，无法拆分供负荷购电")
    beta = np.minimum(negative, np.maximum(grid_load_base, 0.0))
    gamma = negative - beta
    used = context.used_renewable_base + alpha - gamma
    curtailment = context.curtailment_base - alpha + gamma
    grid = context.grid_purchase_base + positive - alpha - beta
    residual = (
        grid + context.available_renewable + context.discharge_power_base
        - (facility + context.charge_power_base + context.grid_sell_base + curtailment)
    )
    cost = float(np.sum(grid * context.price - context.grid_sell_base * context.sell_price))
    carbon = float(np.sum(grid * context.carbon_intensity))
    renewable_numerator = float(np.sum(used + context.renewable_charge_base + context.grid_sell_base))
    renewable_denominator = float(np.sum(context.available_renewable))
    renewable_utilization = renewable_numerator / renewable_denominator
    nonnegative = bool(np.min(used) >= -TOL and np.min(curtailment) >= -TOL and np.min(grid) >= -TOL)
    return {
        "facility": facility,
        "delta": delta,
        "used_renewable": used,
        "curtailment": curtailment,
        "grid_purchase": grid,
        "cost": cost,
        "carbon": carbon,
        "renewable_utilization": renewable_utilization,
        "energy_residual": residual,
        "nonnegative": nonnegative,
    }


def capacity_audit(
    gpu_load: np.ndarray, ai_load: np.ndarray, context: Q2Context, hours: slice | None = None
) -> dict[str, float | bool]:
    """审计全部时域或指定连续窗口内的三类算力/功率容量。"""

    if hours is None:
        non_ai = context.non_ai
    else:
        gpu_load = gpu_load[:, hours]
        ai_load = ai_load[:, hours]
        non_ai = context.non_ai[:, hours]
    it_load = non_ai + ai_load
    facility = context.pue[:, None] * it_load
    gpu_excess = float(np.max(gpu_load - context.max_gpu[:, None]))
    it_excess = float(np.max(it_load - context.max_it[:, None]))
    facility_excess = float(np.max(facility - context.max_facility[:, None]))
    return {
        "gpu_excess": gpu_excess,
        "it_excess": it_excess,
        "facility_excess": facility_excess,
        "feasible": bool(max(gpu_excess, it_excess, facility_excess) <= TOL),
    }


def candidate_options(
    row: pd.Series,
    context: Q2Context,
    max_options: int = 3,
    start_floor: int | None = None,
    finish_ceiling: int | None = None,
) -> list[ScheduleOption]:
    """为小样本精确验证生成有限、可审计的 SLA/截止期可行候选集。

    候选必含官方基准安排。其余候选以低边际碳负荷时段为优先级，但最终
    仍由完整能源账本、容量和成本/新能源守护约束决定是否选中。
    """

    base = source_option(row, context)
    source = str(row["SourceRegion"])
    max_latency = float(row["MaxLatency_ms"])
    allowed_regions = [
        region for region in context.regions
        if context.latency[(source, region)] <= max_latency + TOL
    ]
    if str(row["DelaySensitivity"]) == "High":
        starts = [base.start]
    else:
        duration = float(row["EstimatedDuration_min"]) / 60.0
        lower = int(math.ceil(max(float(row["ArrivalHour"]), float(row["EarliestStartHour"]), start_floor or 0) - TOL))
        upper_bound = min(float(row["LatestFinishHour"]), HORIZON, finish_ceiling or HORIZON)
        upper = int(math.floor(upper_bound - duration + TOL))
        if lower > upper:
            return [base]
        grid = np.linspace(lower, upper, num=min(9, upper - lower + 1), dtype=int).tolist()
        starts = sorted(set([base.start, lower, upper, *grid]))

    scored: list[tuple[float, float, int, str, ScheduleOption]] = []
    power = context.power_by_type[str(row["TaskType"])] * float(row["GPU_Demand"])
    for region in allowed_regions:
        r = context.region_index[region]
        for start in starts:
            option = ScheduleOption(region, int(start), context.latency[(source, region)])
            score_carbon = 0.0
            score_cost = 0.0
            for hour, overlap in task_overlaps(row, option.start):
                marginal_grid_share = max(0.0, 1.0 - context.curtailment_base[r, hour] / max(context.pue[r] * power, TOL))
                score_carbon += overlap * context.pue[r] * power * context.carbon_intensity[r, hour] * marginal_grid_share
                score_cost += overlap * context.pue[r] * power * context.price[r, hour] * marginal_grid_share
            scored.append((score_carbon, score_cost, option.start, region, option))
    scored.sort(key=lambda item: item[:4])
    result = [base]
    for *_, option in scored:
        if option not in result:
            result.append(option)
        if len(result) >= max_options:
            break
    return result


def service_metrics(
    rows: Iterable[pd.Series], options: Iterable[ScheduleOption], context: Q2Context
) -> dict[str, float]:
    """计算各敏感度类别的归一化时延及两类弹性任务平均等待。"""

    records = list(zip(rows, options))
    result: dict[str, float] = {}
    for label, task_type in [("H", "High"), ("M", "Medium"), ("L", "Low")]:
        matching = [(row, option) for row, option in records if str(row["DelaySensitivity"]) == task_type]
        result[f"D_{label}"] = float(np.mean([
            option.latency_ms / float(row["MaxLatency_ms"]) for row, option in matching
        ])) if matching else 0.0
    for label, task_type in [("M", "Medium"), ("L", "Low")]:
        matching = [(row, option) for row, option in records if str(row["DelaySensitivity"]) == task_type]
        result[f"Wait_{label}"] = float(np.mean([
            option.start - float(row["ArrivalHour"]) for row, option in matching
        ])) if matching else 0.0
    result["MigrationCount"] = float(sum(option.region != str(row["SourceRegion"]) for row, option in records))
    return result
