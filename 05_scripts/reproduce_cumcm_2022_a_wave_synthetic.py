"""Synthetic heave-only ODE-to-power demo for CUMCM 2022 A.

This script is not a reproduction of A001's exact paper results. It validates
the reusable interface:

parameter audit -> heave-only ODE -> numerical solver check -> average-power
objective -> damping scan -> artifact/report export.
"""

from __future__ import annotations

import csv
import math
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
from scipy.integrate import solve_ivp


RANDOM_SEED = 20260525
BASE_DT = 0.05
T_END = 120.0
BASE_STABLE_START = 60.0


@dataclass(frozen=True)
class Paths:
    repo_root: Path
    table_dir: Path
    figure_dir: Path

    @classmethod
    def from_repo_root(cls, repo_root: Path) -> "Paths":
        return cls(
            repo_root=repo_root,
            table_dir=repo_root / "06_outputs" / "tables" / "cumcm_2022_a_wave_synthetic",
            figure_dir=repo_root / "06_outputs" / "figures" / "cumcm_2022_a_wave_synthetic",
        )


@dataclass(frozen=True)
class ModelParams:
    floater_mass: float = 4866.0
    oscillator_mass: float = 2433.0
    hydrostatic_stiffness: float = 9000.0
    floater_linear_damping: float = 650.0
    pto_stiffness: float = 12000.0
    wave_force_amplitude: float = 8500.0
    wave_angular_frequency: float = 1.45


def ensure_dirs(paths: Paths) -> None:
    paths.table_dir.mkdir(parents=True, exist_ok=True)
    paths.figure_dir.mkdir(parents=True, exist_ok=True)


def write_csv(df: pd.DataFrame, path: Path) -> None:
    df.to_csv(path, index=False, encoding="utf-8-sig")


def rhs(t: float, state: np.ndarray, params: ModelParams, pto_damping: float) -> np.ndarray:
    x_f, v_f, x_o, v_o = state
    rel_x = x_f - x_o
    rel_v = v_f - v_o
    wave_force = params.wave_force_amplitude * math.cos(params.wave_angular_frequency * t)

    a_f = (
        wave_force
        - params.hydrostatic_stiffness * x_f
        - params.floater_linear_damping * v_f
        - params.pto_stiffness * rel_x
        - pto_damping * rel_v
    ) / params.floater_mass
    a_o = (params.pto_stiffness * rel_x + pto_damping * rel_v) / params.oscillator_mass
    return np.array([v_f, a_f, v_o, a_o], dtype=float)


def simulate_rk4(
    params: ModelParams,
    pto_damping: float,
    dt: float = BASE_DT,
    t_end: float = T_END,
) -> tuple[np.ndarray, np.ndarray]:
    times = np.arange(0.0, t_end + 0.5 * dt, dt)
    states = np.zeros((len(times), 4), dtype=float)
    for idx in range(1, len(times)):
        t = times[idx - 1]
        y = states[idx - 1]
        k1 = rhs(t, y, params, pto_damping)
        k2 = rhs(t + 0.5 * dt, y + 0.5 * dt * k1, params, pto_damping)
        k3 = rhs(t + 0.5 * dt, y + 0.5 * dt * k2, params, pto_damping)
        k4 = rhs(t + dt, y + dt * k3, params, pto_damping)
        states[idx] = y + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    return times, states


def simulate_solve_ivp(
    params: ModelParams,
    pto_damping: float,
    dt: float = BASE_DT,
    t_end: float = T_END,
) -> tuple[np.ndarray, np.ndarray]:
    times = np.arange(0.0, t_end + 0.5 * dt, dt)
    result = solve_ivp(
        fun=lambda t, y: rhs(t, y, params, pto_damping),
        t_span=(0.0, t_end),
        y0=np.zeros(4),
        t_eval=times,
        method="DOP853",
        rtol=1e-9,
        atol=1e-11,
    )
    if not result.success:
        raise RuntimeError(f"solve_ivp failed: {result.message}")
    return times, result.y.T


def power_series(states: np.ndarray, pto_damping: float) -> np.ndarray:
    rel_v = states[:, 1] - states[:, 3]
    return pto_damping * rel_v**2


def average_power(
    times: np.ndarray,
    states: np.ndarray,
    pto_damping: float,
    stable_start: float = BASE_STABLE_START,
) -> float:
    if not np.isfinite(states).all():
        raise FloatingPointError("State trajectory contains non-finite values.")
    mask = times >= stable_start
    if mask.sum() < 2:
        raise ValueError("The averaging window must contain at least two time points.")
    window_times = times[mask]
    window_power = power_series(states[mask], pto_damping)
    if not np.isfinite(window_power).all():
        raise FloatingPointError("Power series contains non-finite values.")
    duration = float(window_times[-1] - window_times[0])
    if duration <= 0.0:
        raise ValueError("The averaging window duration must be positive.")
    value = float(np.trapezoid(window_power, window_times) / duration)
    if not math.isfinite(value):
        raise FloatingPointError("Average power is non-finite.")
    return value


def state_summary(
    times: np.ndarray,
    states: np.ndarray,
    pto_damping: float,
    stable_start: float = BASE_STABLE_START,
) -> dict[str, float]:
    mask = times >= stable_start
    rel_v = states[mask, 1] - states[mask, 3]
    floater = states[mask, 0]
    oscillator = states[mask, 2]
    return {
        "average_power_w": average_power(times, states, pto_damping, stable_start),
        "relative_velocity_rms": float(np.sqrt(np.mean(rel_v**2))),
        "floater_displacement_rms_m": float(np.sqrt(np.mean(floater**2))),
        "oscillator_displacement_rms_m": float(np.sqrt(np.mean(oscillator**2))),
        "max_abs_floater_displacement_m": float(np.max(np.abs(floater))),
        "max_abs_relative_velocity_m_s": float(np.max(np.abs(rel_v))),
    }


def damping_scan(params: ModelParams, damping_values: np.ndarray) -> pd.DataFrame:
    rows = []
    for damping in damping_values:
        times, states = simulate_rk4(params, float(damping))
        row = {"pto_damping": float(damping), "dt": BASE_DT, "stable_start_s": BASE_STABLE_START}
        row.update(state_summary(times, states, float(damping)))
        rows.append(row)
    df = pd.DataFrame(rows)
    return df.sort_values(by="average_power_w", ascending=False).reset_index(drop=True)


def solver_comparison(params: ModelParams, pto_damping: float) -> pd.DataFrame:
    rk_times, rk_states = simulate_rk4(params, pto_damping)
    ivp_times, ivp_states = simulate_solve_ivp(params, pto_damping)
    if not np.allclose(rk_times, ivp_times):
        raise RuntimeError("RK4 and solve_ivp time grids differ.")
    diff = np.abs(rk_states - ivp_states)
    return pd.DataFrame(
        [
            {
                "comparison_pto_damping": pto_damping,
                "dt": BASE_DT,
                "t_end": T_END,
                "max_abs_x_f": float(diff[:, 0].max()),
                "max_abs_v_f": float(diff[:, 1].max()),
                "max_abs_x_o": float(diff[:, 2].max()),
                "max_abs_v_o": float(diff[:, 3].max()),
                "max_abs_state_difference": float(diff.max()),
                "rk4_average_power_w": average_power(rk_times, rk_states, pto_damping),
                "solve_ivp_average_power_w": average_power(ivp_times, ivp_states, pto_damping),
                "average_power_abs_difference_w": abs(
                    average_power(rk_times, rk_states, pto_damping)
                    - average_power(ivp_times, ivp_states, pto_damping)
                ),
            }
        ]
    )


def power_window_sensitivity(params: ModelParams, damping_values: np.ndarray) -> pd.DataFrame:
    rows = []
    for dt in [0.05, 0.025]:
        simulations = []
        for damping in damping_values:
            times, states = simulate_rk4(params, float(damping), dt=dt)
            simulations.append((float(damping), times, states))
        for stable_start in [40.0, 60.0, 80.0]:
            scored = []
            for damping, times, states in simulations:
                scored.append((damping, average_power(times, states, damping, stable_start)))
            best_damping, best_power = max(scored, key=lambda item: item[1])
            rows.append(
                {
                    "dt": dt,
                    "stable_start_s": stable_start,
                    "best_pto_damping": best_damping,
                    "best_average_power_w": float(best_power),
                    "grid_size": len(damping_values),
                    "note": "coarse grid sensitivity, not a proof of global optimum",
                }
            )
    return pd.DataFrame(rows)


def sample_time_series(times: np.ndarray, states: np.ndarray, pto_damping: float) -> pd.DataFrame:
    sample_times = np.array([10.0, 20.0, 40.0, 60.0, 80.0, 100.0, 120.0])
    rows = []
    power = power_series(states, pto_damping)
    for sample_t in sample_times:
        row = {"time_s": float(sample_t), "pto_damping": float(pto_damping)}
        row["floater_displacement_m"] = float(np.interp(sample_t, times, states[:, 0]))
        row["floater_velocity_m_s"] = float(np.interp(sample_t, times, states[:, 1]))
        row["oscillator_displacement_m"] = float(np.interp(sample_t, times, states[:, 2]))
        row["oscillator_velocity_m_s"] = float(np.interp(sample_t, times, states[:, 3]))
        row["instantaneous_power_w"] = float(np.interp(sample_t, times, power))
        rows.append(row)
    return pd.DataFrame(rows)


def parameter_table(params: ModelParams) -> pd.DataFrame:
    descriptions = {
        "floater_mass": "synthetic floater mass",
        "oscillator_mass": "synthetic internal oscillator mass",
        "hydrostatic_stiffness": "synthetic restoring stiffness",
        "floater_linear_damping": "synthetic external linear damping",
        "pto_stiffness": "synthetic PTO spring stiffness",
        "wave_force_amplitude": "synthetic harmonic wave force amplitude",
        "wave_angular_frequency": "synthetic harmonic wave angular frequency",
    }
    units = {
        "floater_mass": "kg",
        "oscillator_mass": "kg",
        "hydrostatic_stiffness": "N/m",
        "floater_linear_damping": "N*s/m",
        "pto_stiffness": "N/m",
        "wave_force_amplitude": "N",
        "wave_angular_frequency": "rad/s",
    }
    rows = []
    for key, value in asdict(params).items():
        rows.append(
            {
                "parameter": key,
                "value": value,
                "unit": units[key],
                "source": "synthetic interface-validation parameter, not A001 paper value",
                "description": descriptions[key],
            }
        )
    return pd.DataFrame(rows)


def write_power_scan_svg(scan_df: pd.DataFrame, path: Path) -> None:
    plot = scan_df.sort_values(by="pto_damping").reset_index(drop=True)
    x = plot["pto_damping"].to_numpy(dtype=float)
    y = plot["average_power_w"].to_numpy(dtype=float)

    width, height = 760, 460
    left, right, top, bottom = 82, 34, 32, 72
    plot_w = width - left - right
    plot_h = height - top - bottom

    x_min, x_max = float(x.min()), float(x.max())
    y_min, y_max = float(y.min()), float(y.max())
    y_pad = 0.08 * (y_max - y_min) if y_max > y_min else 1.0
    y_min -= y_pad
    y_max += y_pad

    def sx(value: float) -> float:
        return left + (value - x_min) / (x_max - x_min) * plot_w

    def sy(value: float) -> float:
        return top + (y_max - value) / (y_max - y_min) * plot_h

    points = " ".join(f"{sx(float(xi)):.2f},{sy(float(yi)):.2f}" for xi, yi in zip(x, y))
    best = scan_df.iloc[0]
    tick_parts = []
    for frac in np.linspace(0.0, 1.0, 5):
        xv = x_min + frac * (x_max - x_min)
        px = sx(xv)
        tick_parts.append(
            f'<line x1="{px:.2f}" y1="{top + plot_h:.2f}" x2="{px:.2f}" y2="{top + plot_h + 6:.2f}" stroke="#555"/>'
        )
        tick_parts.append(
            f'<text x="{px:.2f}" y="{top + plot_h + 24:.2f}" text-anchor="middle" font-size="12">{xv:.0f}</text>'
        )
    for frac in np.linspace(0.0, 1.0, 5):
        yv = y_min + frac * (y_max - y_min)
        py = sy(yv)
        tick_parts.append(f'<line x1="{left - 6:.2f}" y1="{py:.2f}" x2="{left:.2f}" y2="{py:.2f}" stroke="#555"/>')
        tick_parts.append(
            f'<text x="{left - 10:.2f}" y="{py + 4:.2f}" text-anchor="end" font-size="12">{yv:.1f}</text>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="100%" height="100%" fill="#ffffff"/>
<text x="{width / 2:.2f}" y="22" text-anchor="middle" font-size="16" font-family="Arial, sans-serif">Synthetic PTO damping scan</text>
<line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke="#222"/>
<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#222"/>
{''.join(tick_parts)}
<polyline points="{points}" fill="none" stroke="#1f77b4" stroke-width="2.4"/>
<circle cx="{sx(float(best.pto_damping)):.2f}" cy="{sy(float(best.average_power_w)):.2f}" r="5" fill="#d62728"/>
<text x="{sx(float(best.pto_damping)) + 8:.2f}" y="{sy(float(best.average_power_w)) - 8:.2f}" font-size="12" font-family="Arial, sans-serif">best: c={float(best.pto_damping):.0f}, P={float(best.average_power_w):.2f} W</text>
<text x="{left + plot_w / 2:.2f}" y="{height - 18}" text-anchor="middle" font-size="13" font-family="Arial, sans-serif">PTO damping (N*s/m)</text>
<text x="18" y="{top + plot_h / 2:.2f}" transform="rotate(-90 18 {top + plot_h / 2:.2f})" text-anchor="middle" font-size="13" font-family="Arial, sans-serif">Average power (W)</text>
</svg>
"""
    path.write_text(svg, encoding="utf-8")


def artifact_manifest(paths: Paths, artifacts: list[tuple[Path, str, str]]) -> pd.DataFrame:
    rows = []
    for path, kind, description in artifacts:
        rows.append(
            {
                "artifact": str(path.relative_to(paths.repo_root)).replace("\\", "/"),
                "kind": kind,
                "description": description,
                "traceability_boundary": "synthetic validation artifact; not A001 exact reproduction",
            }
        )
    return pd.DataFrame(rows)


def write_report(
    paths: Paths,
    params: ModelParams,
    scan_df: pd.DataFrame,
    comparison_df: pd.DataFrame,
    sensitivity_df: pd.DataFrame,
    artifacts: list[tuple[Path, str, str]],
    report_path: Path,
) -> None:
    best = scan_df.iloc[0]
    comparison = comparison_df.iloc[0]
    stable_best = sensitivity_df.sort_values(by=["best_average_power_w"], ascending=False).iloc[0]
    manifest_lines = "\n".join(
        f"- `{str(path.relative_to(paths.repo_root)).replace('\\', '/')}`: {description}"
        for path, _kind, description in artifacts
    )
    params_lines = "\n".join(
        f"- `{key}` = {value}" for key, value in asdict(params).items()
    )

    report = f"""# CUMCM 2022 A Synthetic Wave-Energy Reproduction Report

## Scope Boundary

This is a synthetic heave-only ODE-to-power interface validation. It is not a
reproduction of A001's exact formulas, official result workbooks, appendix code,
or reported numerical optima.

The purpose is to test whether the stored pipeline can support a runnable chain:

```text
parameter table -> ODE solver -> relative velocity -> average power -> damping scan -> artifact export
```

## Synthetic Model

State vector:

```text
[floater displacement, floater velocity, oscillator displacement, oscillator velocity]
```

Instantaneous power:

```text
P(t) = c_pto * (v_f(t) - v_o(t))^2
```

Parameter values:

{params_lines}

## Main Result

- Damping grid size: {len(scan_df)}
- Base step size: {BASE_DT} s
- Averaging window: t >= {BASE_STABLE_START} s
- Best grid damping: {float(best.pto_damping):.6g} N*s/m
- Best average power: {float(best.average_power_w):.6f} W
- Relative velocity RMS at best damping: {float(best.relative_velocity_rms):.6f} m/s

This result is a baseline grid optimum for the synthetic model only.

## Solver Check

RK4 was compared against `scipy.integrate.solve_ivp` at damping
{float(comparison.comparison_pto_damping):.6g} N*s/m.

- Maximum state difference: {float(comparison.max_abs_state_difference):.6e}
- Average-power absolute difference: {float(comparison.average_power_abs_difference_w):.6e} W

## Window And Step Sensitivity

The largest average power in the sensitivity table occurs at:

- dt = {float(stable_best["dt"]):.3f} s
- averaging window starts at {float(stable_best.stable_start_s):.1f} s
- best damping = {float(stable_best.best_pto_damping):.6g} N*s/m
- best average power = {float(stable_best.best_average_power_w):.6f} W

This table checks coarse numerical sensitivity. It does not prove a global
optimum and does not replace official workbook-template verification.

## Artifact Manifest

{manifest_lines}

## Maturity Recommendation

This run supports changing `wave_energy_dynamic_response_power_optimization_pipeline`
from `candidate` / `needs_reproduction` to `validated_reference`.

Do not promote it to `reusable_template`, `stable_pipeline`, or `SKILL.md`
instruction yet because:

1. A001 exact formulas and appendix code are not reconstructed.
2. A001 submitted result workbooks are unavailable.
3. Official result templates are not filled or verified here.
4. Evidence count remains one source case.
5. The optimization is a coarse deterministic grid over a synthetic model.

## Environment

- Python: {sys.version.split()[0]}
- NumPy: {np.__version__}
- pandas: {pd.__version__}
- SciPy: {scipy.__version__}
- Random seed recorded: {RANDOM_SEED}

## Reproduction Command

```powershell
python 05_scripts/reproduce_cumcm_2022_a_wave_synthetic.py
```
"""
    report_path.write_text(report, encoding="utf-8")


def main() -> None:
    np.random.seed(RANDOM_SEED)
    repo_root = Path(__file__).resolve().parents[1]
    paths = Paths.from_repo_root(repo_root)
    ensure_dirs(paths)

    params = ModelParams()
    damping_values = np.linspace(500.0, 80000.0, 80)

    parameter_path = paths.table_dir / "parameter_table.csv"
    scan_path = paths.table_dir / "damping_scan.csv"
    comparison_path = paths.table_dir / "solver_comparison.csv"
    sensitivity_path = paths.table_dir / "power_window_sensitivity.csv"
    sample_path = paths.table_dir / "time_series_sample.csv"
    manifest_path = paths.table_dir / "artifact_manifest.csv"
    report_path = paths.table_dir / "reproduction_report.md"
    figure_path = paths.figure_dir / "power_scan.svg"

    write_csv(parameter_table(params), parameter_path)

    scan_df = damping_scan(params, damping_values)
    write_csv(scan_df, scan_path)

    best_damping = float(scan_df.iloc[0]["pto_damping"])
    comparison_damping = float(damping_values[len(damping_values) // 2])
    comparison_df = solver_comparison(params, comparison_damping)
    write_csv(comparison_df, comparison_path)

    sensitivity_df = power_window_sensitivity(params, damping_values)
    write_csv(sensitivity_df, sensitivity_path)

    best_times, best_states = simulate_rk4(params, best_damping)
    write_csv(sample_time_series(best_times, best_states, best_damping), sample_path)

    write_power_scan_svg(scan_df, figure_path)

    artifacts = [
        (parameter_path, "table", "synthetic parameter audit table"),
        (scan_path, "table", "PTO damping grid scan sorted by average power"),
        (comparison_path, "table", "RK4 versus solve_ivp solver comparison"),
        (sensitivity_path, "table", "step-size and averaging-window sensitivity summary"),
        (sample_path, "table", "selected time-point state and power export for the best grid damping"),
        (figure_path, "figure", "SVG line chart of damping versus average power"),
        (manifest_path, "manifest", "artifact inventory and traceability boundary"),
        (report_path, "report", "synthetic reproduction report and maturity recommendation"),
    ]
    manifest_df = artifact_manifest(paths, artifacts)
    write_csv(manifest_df, manifest_path)

    write_report(paths, params, scan_df, comparison_df, sensitivity_df, artifacts, report_path)

    print(f"Wrote {len(artifacts)} artifacts.")
    print(f"Best synthetic damping: {best_damping:.6g} N*s/m")
    print(f"Best synthetic average power: {float(scan_df.iloc[0]['average_power_w']):.6f} W")
    print(f"Report: {report_path}")


if __name__ == "__main__":
    main()
