from __future__ import annotations

import math
import time
from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix, csr_matrix


HORIZON_START = 2376
HORIZON_END_EXCLUSIVE = 2406
HOURS = np.arange(HORIZON_END_EXCLUSIVE)
SENSITIVITY_ORDER = {"High": 0, "Medium": 1, "Low": 2}
EXPECTED_SENSITIVITY = {
    "RealTimeInference": "High",
    "BatchInference": "Medium",
    "AITraining": "Low",
}


@dataclass(frozen=True)
class Placement:
    task_id: int
    region: str
    start: int
    end: float
    latency: float
    waiting: int
    overlaps: tuple[tuple[int, float], ...]
    delay_sensitivity: str
    normalized_waiting: float
    normalized_latency: float
    service_delay_risk: float
    solution_phase: str


@dataclass(frozen=True)
class Candidate:
    task_position: int
    task_id: int
    region: str
    region_index: int
    start: int
    end: float
    latency: float
    waiting: int
    overlaps: tuple[tuple[int, float], ...]
    delay_sensitivity: str
    normalized_waiting: float
    normalized_latency: float
    service_delay_risk: float
    migrated: int


def task_overlaps(start: int, duration_hour: float) -> tuple[tuple[int, float], ...]:
    end = start + duration_hour
    values: list[tuple[int, float]] = []
    for hour in range(start, min(HORIZON_END_EXCLUSIVE, math.ceil(end))):
        overlap = max(0.0, min(hour + 1.0, end) - max(float(hour), float(start)))
        if overlap > 1e-12:
            values.append((hour, overlap))
    return tuple(values)


def task_timing(row: pd.Series) -> tuple[int, float, float, float]:
    earliest = max(int(row["ArrivalHour"]), int(row["EarliestStartHour"]))
    duration = float(row["EstimatedDuration_min"]) / 60.0
    deadline = min(float(row["LatestFinishHour"]), float(HORIZON_END_EXCLUSIVE))
    slack = max(0.0, deadline - earliest - duration)
    return earliest, duration, deadline, slack


def risk_components(
    row: pd.Series,
    start: int,
    latency: float,
) -> tuple[int, float, float, float]:
    earliest, _, _, slack = task_timing(row)
    waiting = int(start - earliest)
    sensitivity = str(row["DelaySensitivity"])
    if sensitivity == "High":
        normalized_waiting = 0.0
    elif slack <= 1e-12:
        normalized_waiting = 0.0 if waiting == 0 else float("inf")
    else:
        normalized_waiting = float(waiting / slack)
    max_latency = float(row["MaxLatency_ms"])
    normalized_latency = float(latency / max_latency)
    service_risk = normalized_latency + normalized_waiting
    return waiting, normalized_waiting, normalized_latency, service_risk


class DelaySensitiveReplayScheduler:
    """Chronological rolling dispatcher under the official service rules.

    Tasks are processed in arrival order so that future arrivals cannot alter past
    dispatch decisions.  The same dispatcher reconstructs the hour-2376 boundary
    and produces the official final-24-hour basic schedule.  The MILP class below
    is retained only for deterministic small-instance validation.
    """

    def __init__(
        self,
        data: dict[str, pd.DataFrame],
        workload: pd.DataFrame,
        load_shift_low: bool = False,
        solution_phase: str = "HistoricalChronologicalReplay",
    ):
        self.workload = workload.copy()
        self.load_shift_low = bool(load_shift_low)
        self.solution_phase = str(solution_phase)
        self.regions = sorted(data["gpu"]["Region"].astype(str).unique())
        self.region_index = {region: idx for idx, region in enumerate(self.regions)}
        gpu = data["gpu"].set_index("Region").loc[self.regions]
        self.available_gpu = gpu["Available_GPU"].to_numpy(dtype=float)
        self.max_it = gpu["Max_IT_Power_MW"].to_numpy(dtype=float)
        self.pue = gpu["PUE"].to_numpy(dtype=float)
        self.max_facility = gpu["Max_Facility_Power_MW"].to_numpy(dtype=float)
        self.power = (
            data["power"]
            .set_index("TaskType")["GPU_Power_MW_per_EquivalentGPU"]
            .astype(float)
            .to_dict()
        )
        region_time = data["region_time"].set_index(["Region", "Hour"])
        self.non_ai = np.array([
            [float(region_time.loc[(region, hour), "NonAI_IT_Load_MW"]) for hour in HOURS]
            for region in self.regions
        ])
        self.latency = {
            (str(row.FromRegion), str(row.ToRegion)): float(row.NetworkLatency_ms)
            for row in data["latency"].itertuples()
        }
        self.allowed_cache: dict[tuple[str, float], list[tuple[str, float]]] = {}
        self.gpu_occ = np.zeros((len(self.regions), len(HOURS)), dtype=float)
        self.ai_load = np.zeros_like(self.gpu_occ)
        self.hour_peak_stress = np.zeros(len(HOURS), dtype=float)
        self.placements: dict[int, Placement] = {}
        self.failures: list[dict[str, object]] = []
        self.candidate_evaluations = 0

    def allowed_regions(self, source: str, max_latency: float) -> list[tuple[str, float]]:
        key = (source, max_latency)
        if key not in self.allowed_cache:
            self.allowed_cache[key] = sorted(
                [
                    (region, self.latency[(source, region)])
                    for region in self.regions
                    if self.latency[(source, region)] <= max_latency + 1e-12
                ],
                key=lambda item: (item[1], item[0]),
            )
        return self.allowed_cache[key]

    def feasible_region_score(
        self,
        row: pd.Series,
        region: str,
        overlaps: tuple[tuple[int, float], ...],
        latency: float,
        start: int,
    ) -> tuple[float, ...] | None:
        rid = self.region_index[region]
        gpu = float(row["GPU_Demand"])
        task_power = float(self.power[str(row["TaskType"])])
        projected_gpu_util: list[float] = []
        projected_resource_stress: list[float] = []
        for hour, overlap in overlaps:
            new_gpu = self.gpu_occ[rid, hour] + gpu * overlap
            new_ai = self.ai_load[rid, hour] + gpu * task_power * overlap
            new_it = self.non_ai[rid, hour] + new_ai
            if new_gpu > self.available_gpu[rid] + 1e-9:
                return None
            if new_it > self.max_it[rid] + 1e-9:
                return None
            if new_it * self.pue[rid] > self.max_facility[rid] + 1e-9:
                return None
            gpu_util = new_gpu / self.available_gpu[rid]
            residual_it_capacity = self.max_it[rid] - self.non_ai[rid, hour]
            residual_facility_it_capacity = (
                self.max_facility[rid] / self.pue[rid] - self.non_ai[rid, hour]
            )
            it_util = new_ai / residual_it_capacity
            facility_util = new_ai / residual_facility_it_capacity
            projected_gpu_util.append(gpu_util)
            projected_resource_stress.append(max(gpu_util, it_util, facility_util))
        _, normalized_waiting, normalized_latency, service_risk = risk_components(
            row, start, latency
        )
        migrated = int(region != str(row["SourceRegion"]))
        peak_stress = max(projected_resource_stress)
        mean_stress = float(np.mean(projected_resource_stress))
        peak_gpu_util = max(projected_gpu_util)
        system_peak_stress = max(
            max(float(self.hour_peak_stress[hour]), stress)
            for (hour, _), stress in zip(overlaps, projected_resource_stress)
        )
        if str(row["DelaySensitivity"]) == "High":
            # Real-time tasks start immediately; among SLA-feasible regions,
            # prefer lower latency before considering resource stress.
            return (
                normalized_latency,
                system_peak_stress,
                float(migrated),
                peak_stress,
                mean_stress,
                peak_gpu_util,
            )
        # For flexible tasks the outer loop already enforces the earliest
        # feasible start.  Region selection therefore balances capacity first
        # and only then avoids unnecessary migration / latency.
        return (
            system_peak_stress,
            normalized_waiting,
            float(migrated),
            peak_stress,
            mean_stress,
            peak_gpu_util,
            normalized_latency,
            service_risk,
        )

    def place_one(self, row: pd.Series) -> None:
        earliest, duration, deadline, _ = task_timing(row)
        sensitivity = str(row["DelaySensitivity"])
        if sensitivity == "High":
            starts = [int(row["ArrivalHour"])]
        else:
            last_start = math.floor(deadline - duration + 1e-9)
            starts = range(earliest, last_start + 1)

        best_across_starts: tuple[
            tuple[float, ...], int, str, float, tuple[tuple[int, float], ...], float
        ] | None = None
        for start in starts:
            end = start + duration
            if end > deadline + 1e-9:
                continue
            overlaps = task_overlaps(start, duration)
            best: tuple[tuple[float, ...], str, float] | None = None
            for region, latency in self.allowed_regions(
                str(row["SourceRegion"]), float(row["MaxLatency_ms"])
            ):
                self.candidate_evaluations += 1
                score = self.feasible_region_score(row, region, overlaps, latency, start)
                if score is None:
                    continue
                candidate = (score, region, latency)
                if best is None or candidate < best:
                    best = candidate
            if best is None:
                continue
            if sensitivity == "Low" and self.load_shift_low:
                across_candidate = (
                    best[0], int(start), best[1], float(best[2]), overlaps, float(end)
                )
                if best_across_starts is None or across_candidate < best_across_starts:
                    best_across_starts = across_candidate
                continue
            waiting, normalized_waiting, normalized_latency, service_risk = risk_components(
                row, start, best[2]
            )
            placement = Placement(
                task_id=int(row["TaskID"]),
                region=best[1],
                start=int(start),
                end=float(end),
                latency=float(best[2]),
                waiting=waiting,
                overlaps=overlaps,
                delay_sensitivity=sensitivity,
                normalized_waiting=normalized_waiting,
                normalized_latency=normalized_latency,
                service_delay_risk=service_risk,
                solution_phase=self.solution_phase,
            )
            self.apply(row, placement)
            return

        if best_across_starts is not None:
            _, start, region, latency, overlaps, end = best_across_starts
            waiting, normalized_waiting, normalized_latency, service_risk = risk_components(
                row, start, latency
            )
            placement = Placement(
                task_id=int(row["TaskID"]),
                region=region,
                start=start,
                end=end,
                latency=latency,
                waiting=waiting,
                overlaps=overlaps,
                delay_sensitivity=sensitivity,
                normalized_waiting=normalized_waiting,
                normalized_latency=normalized_latency,
                service_delay_risk=service_risk,
                solution_phase=self.solution_phase,
            )
            self.apply(row, placement)
            return

        self.failures.append({
            "TaskID": int(row["TaskID"]),
            "TaskType": str(row["TaskType"]),
            "DelaySensitivity": sensitivity,
            "ArrivalHour": int(row["ArrivalHour"]),
            "Reason": "No feasible placement in delay-sensitive list scheduling",
        })

    def apply(self, row: pd.Series, placement: Placement) -> None:
        rid = self.region_index[placement.region]
        gpu = float(row["GPU_Demand"])
        task_power = float(self.power[str(row["TaskType"])])
        for hour, overlap in placement.overlaps:
            self.gpu_occ[rid, hour] += gpu * overlap
            self.ai_load[rid, hour] += gpu * task_power * overlap
            gpu_util = self.gpu_occ[:, hour] / self.available_gpu
            it_util = self.ai_load[:, hour] / (
                self.max_it - self.non_ai[:, hour]
            )
            facility_util = self.ai_load[:, hour] / (
                self.max_facility / self.pue - self.non_ai[:, hour]
            )
            self.hour_peak_stress[hour] = float(
                np.maximum.reduce([gpu_util, it_util, facility_util]).max()
            )
        self.placements[placement.task_id] = placement

    def run(self) -> tuple[dict[int, Placement], pd.DataFrame]:
        workload = self.workload.copy()
        workload["DurationHour"] = workload["EstimatedDuration_min"] / 60.0
        workload["Earliest"] = workload[["ArrivalHour", "EarliestStartHour"]].max(axis=1)
        workload["SlackHour"] = (
            workload["LatestFinishHour"] - workload["Earliest"] - workload["DurationHour"]
        )
        workload["SensitivityRank"] = workload["DelaySensitivity"].map(SENSITIVITY_ORDER)
        workload = workload.sort_values(
            ["ArrivalHour", "SensitivityRank", "SlackHour", "GPU_Demand", "TaskID"],
            ascending=[True, True, True, False, True],
        )
        for _, row in workload.iterrows():
            self.place_one(row)
        return self.placements, pd.DataFrame(self.failures)


class FinalHorizonBasicMILP:
    def __init__(
        self,
        data: dict[str, pd.DataFrame],
        tasks: pd.DataFrame,
        fixed_placements: dict[int, Placement],
        time_limit_per_stage: float = 180.0,
    ):
        self.data = data
        self.tasks = tasks.reset_index(drop=True).copy()
        self.fixed_placements = fixed_placements
        self.time_limit_per_stage = float(time_limit_per_stage)
        self.regions = sorted(data["gpu"]["Region"].astype(str).unique())
        self.region_index = {region: idx for idx, region in enumerate(self.regions)}
        gpu = data["gpu"].set_index("Region").loc[self.regions]
        self.available_gpu = gpu["Available_GPU"].to_numpy(dtype=float)
        self.max_it = gpu["Max_IT_Power_MW"].to_numpy(dtype=float)
        self.pue = gpu["PUE"].to_numpy(dtype=float)
        self.max_facility = gpu["Max_Facility_Power_MW"].to_numpy(dtype=float)
        self.power = (
            data["power"]
            .set_index("TaskType")["GPU_Power_MW_per_EquivalentGPU"]
            .astype(float)
            .to_dict()
        )
        region_time = data["region_time"].set_index(["Region", "Hour"])
        self.final_hours = list(range(HORIZON_START, HORIZON_END_EXCLUSIVE))
        self.non_ai = np.array([
            [float(region_time.loc[(region, hour), "NonAI_IT_Load_MW"]) for hour in self.final_hours]
            for region in self.regions
        ])
        self.latency = {
            (str(row.FromRegion), str(row.ToRegion)): float(row.NetworkLatency_ms)
            for row in data["latency"].itertuples()
        }
        self.candidates: list[Candidate] = []
        self.task_candidate_indices: list[list[int]] = [[] for _ in range(len(self.tasks))]
        self.fixed_gpu, self.fixed_ai = self._fixed_loads()
        self.stage_results: list[dict[str, object]] = []

    def _fixed_loads(self) -> tuple[np.ndarray, np.ndarray]:
        gpu_load = np.zeros((len(self.regions), len(self.final_hours)), dtype=float)
        ai_load = np.zeros_like(gpu_load)
        indexed = self.data["workload"].set_index("TaskID")
        hour_index = {hour: idx for idx, hour in enumerate(self.final_hours)}
        for task_id, placement in self.fixed_placements.items():
            row = indexed.loc[task_id]
            rid = self.region_index[placement.region]
            gpu = float(row["GPU_Demand"])
            task_power = float(self.power[str(row["TaskType"])])
            for hour, overlap in placement.overlaps:
                if hour not in hour_index:
                    continue
                hid = hour_index[hour]
                gpu_load[rid, hid] += gpu * overlap
                ai_load[rid, hid] += gpu * task_power * overlap
        return gpu_load, ai_load

    def _allowed_regions(self, row: pd.Series) -> list[tuple[str, float]]:
        source = str(row["SourceRegion"])
        max_latency = float(row["MaxLatency_ms"])
        return sorted(
            [
                (region, self.latency[(source, region)])
                for region in self.regions
                if self.latency[(source, region)] <= max_latency + 1e-12
            ],
            key=lambda item: (item[1], item[0]),
        )

    def build_candidates(self) -> None:
        for position, row in self.tasks.iterrows():
            earliest, duration, deadline, _ = task_timing(row)
            earliest = max(earliest, HORIZON_START)
            sensitivity = str(row["DelaySensitivity"])
            if sensitivity == "High":
                starts = [int(row["ArrivalHour"])]
            else:
                last_start = math.floor(deadline - duration + 1e-9)
                starts = range(earliest, last_start + 1)
            for start in starts:
                if start < HORIZON_START:
                    continue
                end = start + duration
                if end > deadline + 1e-9 or end > HORIZON_END_EXCLUSIVE + 1e-9:
                    continue
                overlaps = task_overlaps(start, duration)
                for region, latency in self._allowed_regions(row):
                    waiting, normalized_waiting, normalized_latency, service_risk = risk_components(
                        row, start, latency
                    )
                    candidate = Candidate(
                        task_position=position,
                        task_id=int(row["TaskID"]),
                        region=region,
                        region_index=self.region_index[region],
                        start=int(start),
                        end=float(end),
                        latency=float(latency),
                        waiting=waiting,
                        overlaps=overlaps,
                        delay_sensitivity=sensitivity,
                        normalized_waiting=normalized_waiting,
                        normalized_latency=normalized_latency,
                        service_delay_risk=service_risk,
                        migrated=int(region != str(row["SourceRegion"])),
                    )
                    idx = len(self.candidates)
                    self.candidates.append(candidate)
                    self.task_candidate_indices[position].append(idx)
            if not self.task_candidate_indices[position]:
                raise RuntimeError(f"TaskID={int(row['TaskID'])} 在最终时域没有候选安排")

    def _base_model(
        self,
    ) -> tuple[LinearConstraint, Bounds, np.ndarray, list[tuple[str, np.ndarray]]]:
        if not self.candidates:
            self.build_candidates()
        n_x = len(self.candidates)
        z_index = n_x
        n_var = n_x + 1
        row_ids: list[int] = []
        col_ids: list[int] = []
        values: list[float] = []
        lower: list[float] = []
        upper: list[float] = []

        assignment_rows: list[int] = []
        for indices in self.task_candidate_indices:
            row_id = len(lower)
            assignment_rows.append(row_id)
            lower.append(1.0)
            upper.append(1.0)
            for idx in indices:
                row_ids.append(row_id)
                col_ids.append(idx)
                values.append(1.0)

        resource_rows: dict[tuple[str, int, int], int] = {}
        for rid, region in enumerate(self.regions):
            for hid, hour in enumerate(self.final_hours):
                gpu_residual = self.available_gpu[rid] - self.fixed_gpu[rid, hid]
                it_residual = self.max_it[rid] - self.non_ai[rid, hid] - self.fixed_ai[rid, hid]
                facility_residual = (
                    self.max_facility[rid] / self.pue[rid]
                    - self.non_ai[rid, hid]
                    - self.fixed_ai[rid, hid]
                )
                if min(gpu_residual, it_residual, facility_residual) < -1e-8:
                    raise RuntimeError(
                        f"固定继承负荷在 {region}-{hour} 已违反容量或功率边界"
                    )
                for kind, residual in (
                    ("gpu", gpu_residual),
                    ("it", it_residual),
                    ("facility", facility_residual),
                ):
                    row_id = len(lower)
                    resource_rows[(kind, rid, hour)] = row_id
                    lower.append(-np.inf)
                    upper.append(float(max(0.0, residual)))
                peak_row = len(lower)
                resource_rows[("peak_gpu", rid, hour)] = peak_row
                lower.append(-np.inf)
                upper.append(float(-self.fixed_gpu[rid, hid]))
                row_ids.append(peak_row)
                col_ids.append(z_index)
                values.append(float(-self.available_gpu[rid]))
                peak_it_row = len(lower)
                resource_rows[("peak_it", rid, hour)] = peak_it_row
                lower.append(-np.inf)
                upper.append(float(-self.fixed_ai[rid, hid]))
                row_ids.append(peak_it_row)
                col_ids.append(z_index)
                values.append(float(-(self.max_it[rid] - self.non_ai[rid, hid])))
                peak_facility_row = len(lower)
                resource_rows[("peak_facility", rid, hour)] = peak_facility_row
                lower.append(-np.inf)
                upper.append(float(-self.fixed_ai[rid, hid] * self.pue[rid]))
                row_ids.append(peak_facility_row)
                col_ids.append(z_index)
                values.append(
                    float(
                        -(
                            self.max_facility[rid]
                            - self.non_ai[rid, hid] * self.pue[rid]
                        )
                    )
                )

        hour_set = set(self.final_hours)
        for idx, candidate in enumerate(self.candidates):
            task_row = self.tasks.iloc[candidate.task_position]
            gpu = float(task_row["GPU_Demand"])
            task_power = float(self.power[str(task_row["TaskType"])])
            rid = candidate.region_index
            for hour, overlap in candidate.overlaps:
                if hour not in hour_set:
                    continue
                for kind, coefficient in (
                    ("gpu", gpu * overlap),
                    ("it", gpu * task_power * overlap),
                    ("facility", gpu * task_power * overlap),
                    ("peak_gpu", gpu * overlap),
                    ("peak_it", gpu * task_power * overlap),
                    ("peak_facility", gpu * task_power * overlap * self.pue[rid]),
                ):
                    row_ids.append(resource_rows[(kind, rid, hour)])
                    col_ids.append(idx)
                    values.append(float(coefficient))

        matrix = coo_matrix(
            (values, (row_ids, col_ids)), shape=(len(lower), n_var)
        ).tocsr()
        constraint = LinearConstraint(matrix, np.asarray(lower), np.asarray(upper))
        bounds = Bounds(np.zeros(n_var), np.ones(n_var))
        integrality = np.zeros(n_var, dtype=np.uint8)
        integrality[:n_x] = 1

        objectives: list[tuple[str, np.ndarray]] = []
        stage_specs = [
            ("F_H_network", "High", "network"),
            ("F_M_waiting", "Medium", "waiting"),
            ("rho_peak_resource", None, "peak"),
            ("F_L_waiting", "Low", "waiting"),
            ("M_migration", None, "migration"),
        ]
        for name, sensitivity, kind in stage_specs:
            c = np.zeros(n_var, dtype=float)
            if kind == "waiting":
                for idx, candidate in enumerate(self.candidates):
                    if candidate.delay_sensitivity == sensitivity:
                        c[idx] = candidate.normalized_waiting
            elif kind == "network":
                for idx, candidate in enumerate(self.candidates):
                    if candidate.delay_sensitivity == sensitivity:
                        c[idx] = candidate.normalized_latency
            elif kind == "migration":
                for idx, candidate in enumerate(self.candidates):
                    c[idx] = float(candidate.migrated)
            elif kind == "peak":
                c[z_index] = 1.0
            objectives.append((name, c))
        return constraint, bounds, integrality, objectives

    def solve(self) -> tuple[dict[int, Placement], pd.DataFrame]:
        base_constraint, bounds, integrality, objectives = self._base_model()
        constraints: list[LinearConstraint] = [base_constraint]
        lower_bounds = np.asarray(bounds.lb, dtype=float).copy()
        upper_bounds = np.asarray(bounds.ub, dtype=float).copy()
        n_x = len(self.candidates)
        final_result = None
        for stage_index, (stage_name, objective) in enumerate(objectives, start=1):
            active_before = int(np.count_nonzero(upper_bounds[:n_x] > 0.5))
            started = time.perf_counter()
            result = milp(
                c=objective,
                integrality=integrality,
                bounds=Bounds(lower_bounds, upper_bounds),
                constraints=constraints,
                options={
                    "disp": False,
                    "presolve": True,
                    "time_limit": self.time_limit_per_stage,
                    "mip_rel_gap": 0.0,
                },
            )
            runtime = time.perf_counter() - started
            if not result.success or result.x is None:
                raise RuntimeError(
                    f"词典序阶段 {stage_name} 求解失败: status={result.status}, message={result.message}"
                )
            value = float(objective @ result.x)
            self.stage_results.append({
                "StageOrder": stage_index,
                "StageName": stage_name,
                "ObjectiveValue": value,
                "PreservedUpperBound": value,
                "Runtime_s": runtime,
                "Status": int(result.status),
                "Success": bool(result.success),
                "MIPGap": None if getattr(result, "mip_gap", None) is None else float(result.mip_gap),
                "MIPNodeCount": None
                if getattr(result, "mip_node_count", None) is None
                else int(result.mip_node_count),
                "ActiveCandidateCount": active_before,
                "Message": str(result.message),
            })
            final_result = result
            if stage_index < len(objectives):
                tolerance = 1e-7 * max(1.0, abs(value))
                preserved_upper = value + tolerance
                self.stage_results[-1]["PreservedUpperBound"] = preserved_upper
                constraints.append(
                    LinearConstraint(
                        csr_matrix(objective.reshape(1, -1)),
                        -np.inf,
                        preserved_upper,
                    )
                )

                # Exact candidate reduction for later stages.  The reduction
                # is applied only when the current optimum reaches a separable
                # task-wise lower bound, so it removes no solution that could
                # satisfy the preserved lexicographic optimum.
                prune_tolerance = 1e-9
                if stage_name in {"F_M_waiting", "F_L_waiting"} and value <= prune_tolerance:
                    positive = objective[:n_x] > prune_tolerance
                    upper_bounds[:n_x][positive] = 0.0
                elif stage_name == "F_H_network":
                    task_minimum: dict[int, float] = {}
                    for idx, candidate in enumerate(self.candidates):
                        if candidate.delay_sensitivity != "High":
                            continue
                        current = task_minimum.get(candidate.task_position, float("inf"))
                        task_minimum[candidate.task_position] = min(current, float(objective[idx]))
                    theoretical_lower = float(sum(task_minimum.values()))
                    if value <= theoretical_lower + prune_tolerance:
                        for idx, candidate in enumerate(self.candidates):
                            if candidate.delay_sensitivity != "High":
                                continue
                            if objective[idx] > task_minimum[candidate.task_position] + prune_tolerance:
                                upper_bounds[idx] = 0.0

        assert final_result is not None and final_result.x is not None
        selected = np.flatnonzero(final_result.x[: len(self.candidates)] > 0.5)
        placements: dict[int, Placement] = {}
        for idx in selected:
            candidate = self.candidates[int(idx)]
            placements[candidate.task_id] = Placement(
                task_id=candidate.task_id,
                region=candidate.region,
                start=candidate.start,
                end=candidate.end,
                latency=candidate.latency,
                waiting=candidate.waiting,
                overlaps=candidate.overlaps,
                delay_sensitivity=candidate.delay_sensitivity,
                normalized_waiting=candidate.normalized_waiting,
                normalized_latency=candidate.normalized_latency,
                service_delay_risk=candidate.service_delay_risk,
                solution_phase="FinalBasicMILP",
            )
        if len(placements) != len(self.tasks):
            raise RuntimeError(
                f"MILP 选择任务数 {len(placements)} 与输入任务数 {len(self.tasks)} 不一致"
            )
        return placements, pd.DataFrame(self.stage_results)


def schedule_to_frame(
    workload: pd.DataFrame,
    placements: dict[int, Placement],
) -> pd.DataFrame:
    indexed = workload.set_index("TaskID")
    rows: list[dict[str, object]] = []
    for task_id, placement in placements.items():
        row = indexed.loc[task_id]
        rows.append({
            "TaskID": int(task_id),
            "TaskType": str(row["TaskType"]),
            "DelaySensitivity": str(row["DelaySensitivity"]),
            "ExecutionMode": str(row["ExecutionMode"]),
            "SourceRegion": str(row["SourceRegion"]),
            "ExecutionRegion": placement.region,
            "ArrivalHour": int(row["ArrivalHour"]),
            "EarliestStartHour": int(row["EarliestStartHour"]),
            "StartHour": int(placement.start),
            "EndTime": float(placement.end),
            "EstimatedDuration_min": float(row["EstimatedDuration_min"]),
            "GPU_Demand": float(row["GPU_Demand"]),
            "WaitingHour": int(placement.waiting),
            "NormalizedWaiting": float(placement.normalized_waiting),
            "NetworkLatency_ms": float(placement.latency),
            "MaxLatency_ms": float(row["MaxLatency_ms"]),
            "NormalizedNetworkLatency": float(placement.normalized_latency),
            "ServiceDelayRisk": float(placement.service_delay_risk),
            "LatestFinishHour": float(row["LatestFinishHour"]),
            "Migrated": placement.region != str(row["SourceRegion"]),
            "SolutionPhase": placement.solution_phase,
            "CarryInAt2376": placement.start < HORIZON_START and placement.end > HORIZON_START,
            "BacklogAt2376": int(row["ArrivalHour"]) < HORIZON_START and placement.start >= HORIZON_START,
            "ArrivesInFinal24": HORIZON_START <= int(row["ArrivalHour"]) <= 2399,
            "ActiveInFinal24": placement.start < 2400 and placement.end > HORIZON_START,
            "TerminalClearance": placement.end > 2400,
        })
    return pd.DataFrame(rows).sort_values("TaskID", ignore_index=True)


def build_region_hour_table(
    data: dict[str, pd.DataFrame],
    schedule: pd.DataFrame,
) -> pd.DataFrame:
    regions = sorted(data["gpu"]["Region"].astype(str).unique())
    region_index = {region: idx for idx, region in enumerate(regions)}
    gpu = data["gpu"].set_index("Region").loc[regions]
    available_gpu = gpu["Available_GPU"].to_numpy(dtype=float)
    max_it = gpu["Max_IT_Power_MW"].to_numpy(dtype=float)
    pue = gpu["PUE"].to_numpy(dtype=float)
    max_facility = gpu["Max_Facility_Power_MW"].to_numpy(dtype=float)
    power = (
        data["power"]
        .set_index("TaskType")["GPU_Power_MW_per_EquivalentGPU"]
        .astype(float)
        .to_dict()
    )
    region_time = data["region_time"].set_index(["Region", "Hour"])
    non_ai = np.array([
        [float(region_time.loc[(region, hour), "NonAI_IT_Load_MW"]) for hour in HOURS]
        for region in regions
    ])
    gpu_occ = np.zeros((len(regions), len(HOURS)), dtype=float)
    ai_load = np.zeros_like(gpu_occ)
    active_count = np.zeros_like(gpu_occ, dtype=np.int32)
    for row in schedule.itertuples(index=False):
        rid = region_index[str(row.ExecutionRegion)]
        duration = float(row.EstimatedDuration_min) / 60.0
        task_power = float(power[str(row.TaskType)])
        for hour, overlap in task_overlaps(int(row.StartHour), duration):
            gpu_occ[rid, hour] += float(row.GPU_Demand) * overlap
            ai_load[rid, hour] += float(row.GPU_Demand) * task_power * overlap
            active_count[rid, hour] += 1
    rows: list[dict[str, object]] = []
    for rid, region in enumerate(regions):
        it_load = non_ai[rid] + ai_load[rid]
        facility_load = it_load * pue[rid]
        for hour in HOURS:
            gpu_utilization = float(gpu_occ[rid, hour] / available_gpu[rid])
            it_utilization = float(it_load[hour] / max_it[rid])
            facility_utilization = float(facility_load[hour] / max_facility[rid])
            residual_it_capacity = max_it[rid] - non_ai[rid, hour]
            residual_facility_it_capacity = (
                max_facility[rid] / pue[rid] - non_ai[rid, hour]
            )
            ai_it_residual_utilization = float(
                ai_load[rid, hour] / residual_it_capacity
            )
            ai_facility_residual_utilization = float(
                ai_load[rid, hour] / residual_facility_it_capacity
            )
            rows.append({
                "Hour": int(hour),
                "Region": region,
                "GPU_Used_EquivalentGPUh": float(gpu_occ[rid, hour]),
                "Available_GPU": float(available_gpu[rid]),
                "GPU_Utilization": gpu_utilization,
                "ActiveTaskCount": int(active_count[rid, hour]),
                "AI_IT_Load_MW": float(ai_load[rid, hour]),
                "NonAI_IT_Load_MW": float(non_ai[rid, hour]),
                "IT_Load_MW": float(it_load[hour]),
                "Max_IT_Power_MW": float(max_it[rid]),
                "IT_Utilization": it_utilization,
                "AI_IT_ResidualCapacityUtilization": ai_it_residual_utilization,
                "Facility_Load_MW": float(facility_load[hour]),
                "Max_Facility_Power_MW": float(max_facility[rid]),
                "Facility_Utilization": facility_utilization,
                "AI_Facility_ResidualCapacityUtilization": ai_facility_residual_utilization,
                "ResourceStress": max(
                    gpu_utilization,
                    ai_it_residual_utilization,
                    ai_facility_residual_utilization,
                ),
            })
    return pd.DataFrame(rows)


def solve_delay_sensitive_dispatch(
    data: dict[str, pd.DataFrame],
    time_limit_per_stage: float = 180.0,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, dict[str, object]]:
    """Solve the official workload with a two-phase basic list scheduler.

    ``time_limit_per_stage`` is retained for API compatibility with the small
    exact MILP validator.  Historical tasks reconstruct the hour-2376 boundary
    chronologically.  The known final-24-hour arrivals are then scheduled by
    service class: real-time first, batch inference second, and time-flexible
    training last with explicit within-window load shifting.
    """
    workload = data["workload"].copy()
    prior_tasks = workload[workload["ArrivalHour"] < HORIZON_START].copy()
    final_tasks = workload[workload["ArrivalHour"] >= HORIZON_START].copy()
    started = time.perf_counter()
    dispatcher = DelaySensitiveReplayScheduler(
        data,
        prior_tasks,
        load_shift_low=False,
        solution_phase="HistoricalChronologicalReplay",
    )
    _, prior_failures = dispatcher.run()
    if not prior_failures.empty:
        raise RuntimeError(
            f"历史边界回放失败任务数: {len(prior_failures)}"
        )

    final_tasks["DurationHour"] = final_tasks["EstimatedDuration_min"] / 60.0
    final_tasks["Earliest"] = final_tasks[["ArrivalHour", "EarliestStartHour"]].max(axis=1)
    final_tasks["SlackHour"] = (
        np.minimum(final_tasks["LatestFinishHour"], HORIZON_END_EXCLUSIVE)
        - final_tasks["Earliest"]
        - final_tasks["DurationHour"]
    )
    final_tasks["GPUHour"] = final_tasks["GPU_Demand"] * final_tasks["DurationHour"]
    final_tasks["SensitivityRank"] = final_tasks["DelaySensitivity"].map(SENSITIVITY_ORDER)
    final_tasks = final_tasks.sort_values(
        ["SensitivityRank", "SlackHour", "GPUHour", "ArrivalHour", "TaskID"],
        ascending=[True, True, False, True, True],
    )
    dispatcher.load_shift_low = True
    dispatcher.solution_phase = "FinalSensitivityAwareDispatch"
    for _, row in final_tasks.iterrows():
        dispatcher.place_one(row)
    runtime = time.perf_counter() - started
    if dispatcher.failures:
        raise RuntimeError(
            f"基础分级调度失败任务数: {len(dispatcher.failures)}"
        )
    schedule = schedule_to_frame(workload, dispatcher.placements)
    region_hour = build_region_hour_table(data, schedule)
    final_arrivals = schedule[schedule["ArrivesInFinal24"]]
    metric_values = [
        (
            "F_H_network",
            float(
                final_arrivals.loc[
                    final_arrivals.DelaySensitivity == "High",
                    "NormalizedNetworkLatency",
                ].sum()
            ),
            "实时任务到达即开工后的低时延区域择优指标",
        ),
        (
            "F_M_waiting",
            float(
                final_arrivals.loc[
                    final_arrivals.DelaySensitivity == "Medium", "NormalizedWaiting"
                ].sum()
            ),
            "批量推理等待损失",
        ),
        (
            "rho_peak_resource",
            float(
                region_hour.loc[
                    region_hour.Hour.between(HORIZON_START, HORIZON_END_EXCLUSIVE - 1),
                    "ResourceStress",
                ].max()
            ),
            "滚动区域选择使用的AI可调度剩余容量压力峰值（GPU、IT、设施三者取最大）",
        ),
        (
            "F_L_waiting",
            float(
                final_arrivals.loc[
                    final_arrivals.DelaySensitivity == "Low", "NormalizedWaiting"
                ].sum()
            ),
            "训练任务承担填谷后的等待损失",
        ),
        (
            "z_peak_gpu_display",
            float(
                region_hour.loc[
                    region_hour.Hour.between(HORIZON_START, HORIZON_END_EXCLUSIVE - 1),
                    "GPU_Utilization",
                ].max()
            ),
            "2376–2405调度窗口（含末端结清）的峰值GPU利用率；2376–2399最后24小时展示值另行报告",
        ),
        (
            "M_migration",
            float(final_arrivals["Migrated"].sum()),
            "最终24小时实际到达任务跨区数",
        ),
    ]
    stage_results = pd.DataFrame([
        {
            "StageOrder": order,
            "StageName": name,
            "ObjectiveValue": value,
            "PreservedUpperBound": value,
            "Runtime_s": runtime if order == 1 else 0.0,
            "Status": 0,
            "Success": True,
            "MIPGap": np.nan,
            "MIPNodeCount": np.nan,
            "ActiveCandidateCount": int(dispatcher.candidate_evaluations),
            "Message": role + "；该值为滚动调度结果复算值，不作全局最优声明",
        }
        for order, (name, value, role) in enumerate(metric_values, start=1)
    ])
    boundary_summary = {
        "prior_task_count": int(len(prior_tasks)),
        "fixed_prior_count": int(len(prior_tasks)),
        "carry_in_count": int(schedule["CarryInAt2376"].sum()),
        "backlog_reoptimized_count": int(schedule["BacklogAt2376"].sum()),
        "final_dispatch_task_count": int(schedule["ArrivesInFinal24"].sum()),
        "candidate_evaluation_count": int(dispatcher.candidate_evaluations),
        "boundary_policy": "chronological-arrival replay",
        "final_policy": "High immediate -> Medium earliest -> Low time-region valley filling",
        "reported_metric_order": [
            "F_H_network",
            "F_M_waiting",
            "rho_peak_resource",
            "F_L_waiting",
            "z_peak_gpu_display",
            "M_migration",
        ],
        "dispatch_rule_order": [
            "Historical tasks: chronological arrival replay",
            "Final arrivals: High before Medium before Low",
            "High: arrival-hour start and minimum SLA-feasible latency",
            "Medium: earliest feasible start",
            "Low: minimum projected hourly system resource stress over feasible starts",
            "Avoid migration when preceding criteria tie",
            "Minimum normalized latency as final flexible-task tie break",
        ],
        "dispatch_runtime_s": float(runtime),
        "exact_milp_role": "small-instance validation only",
    }
    return schedule, region_hour, stage_results, boundary_summary
