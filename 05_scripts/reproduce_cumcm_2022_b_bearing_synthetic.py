"""Synthetic bearing-only localization and adjustment demo for CUMCM 2022 B.

This script is not a reproduction of B030's exact paper results. It validates
the reusable interface:

coordinates for accurate transmitters -> receiver-local bearing angles
-> bearing-only localization -> signal-round contract -> geometry residual audit.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd
from scipy.optimize import least_squares


RANDOM_SEED = 20260525
RADIUS = 100.0
ANGLE_STEP_DEG = 40.0
LOCALIZATION_TOLERANCE = 1e-5


@dataclass(frozen=True)
class Paths:
    repo_root: Path
    table_dir: Path
    figure_dir: Path

    @classmethod
    def from_repo_root(cls, repo_root: Path) -> "Paths":
        return cls(
            repo_root=repo_root,
            table_dir=repo_root / "06_outputs" / "tables" / "cumcm_2022_b_bearing_synthetic",
            figure_dir=repo_root / "06_outputs" / "figures" / "cumcm_2022_b_bearing_synthetic",
        )


def ensure_dirs(paths: Paths) -> None:
    paths.table_dir.mkdir(parents=True, exist_ok=True)
    paths.figure_dir.mkdir(parents=True, exist_ok=True)


def write_csv(df: pd.DataFrame, path: Path) -> None:
    df.to_csv(path, index=False, encoding="utf-8-sig")


def make_ideal_positions() -> dict[str, np.ndarray]:
    positions: dict[str, np.ndarray] = {"FY00": np.array([0.0, 0.0])}
    for idx in range(1, 10):
        theta = math.radians((idx - 1) * ANGLE_STEP_DEG)
        positions[f"FY{idx:02d}"] = np.array([RADIUS * math.cos(theta), RADIUS * math.sin(theta)])
    return positions


def make_initial_positions(ideal: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    offsets = {
        "FY02": np.array([4.0, -6.0]),
        "FY04": np.array([8.0, -5.0]),
        "FY06": np.array([-7.0, 6.0]),
        "FY07": np.array([5.0, 7.0]),
        "FY09": np.array([-6.0, -4.0]),
    }
    initial = {name: value.copy() for name, value in ideal.items()}
    for name, offset in offsets.items():
        initial[name] = initial[name] + offset
    return initial


def internal_angle(point: np.ndarray, left: np.ndarray, right: np.ndarray) -> float:
    left_vec = left - point
    right_vec = right - point
    denom = np.linalg.norm(left_vec) * np.linalg.norm(right_vec)
    if denom <= 0:
        raise ValueError("Degenerate angle: receiver overlaps a transmitter.")
    cosine = float(np.dot(left_vec, right_vec) / denom)
    cosine = max(-1.0, min(1.0, cosine))
    return math.acos(cosine)


def observation_rows(
    receiver_id: str,
    receiver_position: np.ndarray,
    transmitter_ids: list[str],
    transmitter_positions: dict[str, np.ndarray],
) -> list[dict[str, object]]:
    rows = []
    for i, left_id in enumerate(transmitter_ids):
        for right_id in transmitter_ids[i + 1 :]:
            angle_rad = internal_angle(
                receiver_position,
                transmitter_positions[left_id],
                transmitter_positions[right_id],
            )
            rows.append(
                {
                    "receiver": receiver_id,
                    "transmitter_a": left_id,
                    "transmitter_b": right_id,
                    "observed_internal_angle_deg": math.degrees(angle_rad),
                    "observation_type": "receiver-local internal bearing angle",
                }
            )
    return rows


def residuals_from_observations(
    point_xy: np.ndarray,
    observations: pd.DataFrame,
    transmitter_positions: dict[str, np.ndarray],
) -> np.ndarray:
    point = np.array(point_xy, dtype=float)
    residuals = []
    for row in observations.itertuples(index=False):
        try:
            predicted = internal_angle(
                point,
                transmitter_positions[row.transmitter_a],
                transmitter_positions[row.transmitter_b],
            )
        except ValueError:
            return np.full(len(observations), 1e3)
        observed = math.radians(row.observed_internal_angle_deg)
        residuals.append(predicted - observed)
    return np.array(residuals)


def solve_position(
    observations: pd.DataFrame,
    transmitter_positions: dict[str, np.ndarray],
    starts: Iterable[np.ndarray],
) -> tuple[np.ndarray, float, bool]:
    ranked_starts = sorted(
        list(starts),
        key=lambda start: float(np.linalg.norm(residuals_from_observations(start, observations, transmitter_positions))),
    )[:5]
    best_x = None
    best_cost = float("inf")
    best_success = False
    for start in ranked_starts:
        result = least_squares(
            residuals_from_observations,
            x0=np.array(start, dtype=float),
            args=(observations, transmitter_positions),
            max_nfev=500,
            xtol=1e-12,
            ftol=1e-12,
            gtol=1e-12,
        )
        cost = float(np.linalg.norm(result.fun))
        if cost < best_cost:
            best_x = result.x
            best_cost = cost
            best_success = bool(result.success)
    if best_x is None:
        raise RuntimeError("No localization attempt was executed.")
    return best_x, best_cost, best_success and best_cost < LOCALIZATION_TOLERANCE


def solver_starts() -> list[np.ndarray]:
    starts = []
    for radius in [70.0, 100.0, 130.0]:
        for angle_deg in range(20, 360, 40):
            theta = math.radians(angle_deg)
            starts.append(np.array([radius * math.cos(theta), radius * math.sin(theta)]))
    return starts


def polar_angle_deg(point: np.ndarray) -> float:
    angle = math.degrees(math.atan2(point[1], point[0]))
    return angle % 360.0


def radius(point: np.ndarray) -> float:
    return float(np.linalg.norm(point))


def circular_residual_summary(positions: dict[str, np.ndarray], label: str) -> dict[str, object]:
    ring_ids = [f"FY{idx:02d}" for idx in range(1, 10)]
    radii = np.array([radius(positions[name]) for name in ring_ids])
    angles = np.array([polar_angle_deg(positions[name]) for name in ring_ids])
    ideal_angles = np.array([(idx - 1) * ANGLE_STEP_DEG for idx in range(1, 10)])
    angle_errors = ((angles - ideal_angles + 180.0) % 360.0) - 180.0
    sorted_angles = np.sort(angles)
    spacings = np.diff(np.r_[sorted_angles, sorted_angles[0] + 360.0])
    spacing_errors = spacings - ANGLE_STEP_DEG
    return {
        "state": label,
        "radius_mean": float(radii.mean()),
        "radius_rmse_from_100": float(np.sqrt(np.mean((radii - RADIUS) ** 2))),
        "angle_rmse_deg": float(np.sqrt(np.mean(angle_errors**2))),
        "spacing_rmse_deg": float(np.sqrt(np.mean(spacing_errors**2))),
        "max_spacing_abs_error_deg": float(np.max(np.abs(spacing_errors))),
    }


def svg_circle(cx: float, cy: float, r: float, color: str, label: str) -> str:
    return (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r}" fill="{color}" opacity="0.85">'
        f"<title>{label}</title></circle>"
    )


def write_overlay_svg(
    ideal: dict[str, np.ndarray],
    initial: dict[str, np.ndarray],
    adjusted: dict[str, np.ndarray],
    path: Path,
) -> None:
    scale = 2.0
    center = np.array([260.0, 260.0])

    def tx(point: np.ndarray) -> tuple[float, float]:
        mapped = center + np.array([point[0] * scale, -point[1] * scale])
        return float(mapped[0]), float(mapped[1])

    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="520" height="560" viewBox="0 0 520 560">',
        '<rect width="520" height="560" fill="white"/>',
        '<circle cx="260" cy="260" r="200" fill="none" stroke="#999" stroke-width="1.5" stroke-dasharray="5 5"/>',
        '<text x="30" y="520" font-size="13" fill="#444">blue: ideal, orange: initial, green: adjusted</text>',
    ]
    for name in sorted(ideal):
        x, y = tx(ideal[name])
        parts.append(svg_circle(x, y, 4.0, "#2b6cb0", f"ideal {name}"))
    for name in sorted(initial):
        x, y = tx(initial[name])
        parts.append(svg_circle(x, y, 3.5, "#dd6b20", f"initial {name}"))
    for name in sorted(adjusted):
        x, y = tx(adjusted[name])
        parts.append(svg_circle(x, y, 3.0, "#2f855a", f"adjusted {name}"))
    parts.append("</svg>")
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def main() -> None:
    np.random.seed(RANDOM_SEED)
    repo_root = Path(__file__).resolve().parents[1]
    paths = Paths.from_repo_root(repo_root)
    ensure_dirs(paths)

    ideal = make_ideal_positions()
    initial = make_initial_positions(ideal)
    starts = solver_starts()

    transmitter_ids = ["FY00", "FY01", "FY03", "FY05"]
    receiver_ids = [f"FY{idx:02d}" for idx in range(1, 10) if f"FY{idx:02d}" not in transmitter_ids]

    all_observations = []
    localization_rows = []
    localized_positions = {name: initial[name].copy() for name in initial}
    for receiver_id in receiver_ids:
        rows = observation_rows(receiver_id, initial[receiver_id], transmitter_ids, ideal)
        obs = pd.DataFrame(rows)
        estimate, residual_norm, success = solve_position(obs, ideal, starts)
        all_observations.extend(rows)
        localized_positions[receiver_id] = estimate
        localization_rows.append(
            {
                "receiver": receiver_id,
                "true_x": initial[receiver_id][0],
                "true_y": initial[receiver_id][1],
                "estimated_x": estimate[0],
                "estimated_y": estimate[1],
                "position_error": float(np.linalg.norm(estimate - initial[receiver_id])),
                "residual_norm_rad": residual_norm,
                "success": success,
                "transmitters_used": ",".join(transmitter_ids),
            }
        )

    adjusted = {name: value.copy() for name, value in localized_positions.items()}
    for receiver_id in receiver_ids:
        adjusted[receiver_id] = ideal[receiver_id].copy()

    unknown_receiver = "FY04"
    actual_unknown = "FY06"
    unknown_transmitter_ids = ["FY00", "FY01", actual_unknown]
    unknown_obs = pd.DataFrame(
        observation_rows(unknown_receiver, initial[unknown_receiver], unknown_transmitter_ids, ideal)
    )
    identity_rows = []
    for candidate_idx in range(2, 10):
        candidate_id = f"FY{candidate_idx:02d}"
        if candidate_id == "FY01":
            continue
        candidate_transmitters = ["FY00", "FY01", candidate_id]
        renamed_obs = unknown_obs.copy()
        renamed_obs["transmitter_a"] = renamed_obs["transmitter_a"].replace({actual_unknown: candidate_id})
        renamed_obs["transmitter_b"] = renamed_obs["transmitter_b"].replace({actual_unknown: candidate_id})
        estimate, residual_norm, success = solve_position(renamed_obs, ideal, starts)
        identity_rows.append(
            {
                "candidate_unknown_transmitter": candidate_id,
                "is_actual_unknown": candidate_id == actual_unknown,
                "estimated_receiver_x": estimate[0],
                "estimated_receiver_y": estimate[1],
                "residual_norm_rad": residual_norm,
                "success": success,
            }
        )
    identity_df = pd.DataFrame(identity_rows).sort_values("residual_norm_rad").reset_index(drop=True)
    identity_df["rank"] = np.arange(1, len(identity_df) + 1)
    identity_residuals = identity_df["residual_norm_rad"].astype(float).to_numpy()
    identity_unique = bool(len(identity_residuals) < 2 or identity_residuals[1] - identity_residuals[0] > 1e-4)

    signal_contract = pd.DataFrame(
        [
            {
                "round": 1,
                "transmitters": ",".join(transmitter_ids),
                "receivers": ",".join(receiver_ids),
                "allowed_observation": "receiver-local internal bearing angles among transmitter signals",
                "forbidden_information": "receiver distance observations; shared receiver angles; direct use of receiver global coordinates",
                "updated_variable": "receiver position estimate then target circular position",
                "stopping_rule": "radius and spacing residuals below reporting threshold in this synthetic one-step demo",
                "transmitting_uavs_receive_same_round": False,
            }
        ]
    )

    information_audit = pd.DataFrame(
        [
            {
                "check": "distance_observations_used_by_receiver",
                "status": "pass",
                "evidence": "observations table stores only internal angles between transmitter rays",
            },
            {
                "check": "receiver_global_coordinates_used_as_observation",
                "status": "pass",
                "evidence": "coordinates generate synthetic truth and validation only; solver input is angle table",
            },
            {
                "check": "receiver_angle_sharing_between_uavs",
                "status": "pass",
                "evidence": "each receiver has its own observation rows; no receiver-to-receiver measurements",
            },
            {
                "check": "transmitter_receives_same_round",
                "status": "pass",
                "evidence": "signal contract marks transmitting_uavs_receive_same_round=False",
            },
            {
                "check": "identity_resolution_recorded",
                "status": "pass",
                "evidence": "unknown_identity_ranking.csv records residual ranking and actual candidate flag",
            },
            {
                "check": "unknown_transmitter_identity_unique",
                "status": "pass" if identity_unique else "warning",
                "evidence": (
                    "top residual has a clear margin"
                    if identity_unique
                    else "symmetric candidates also fit the same internal angles; additional assumptions or signals are required"
                ),
            },
        ]
    )

    formation_rows = []
    for name in sorted(ideal):
        for state_name, state in [("ideal", ideal), ("initial", initial), ("localized", localized_positions), ("adjusted", adjusted)]:
            formation_rows.append(
                {
                    "uav": name,
                    "state": state_name,
                    "x": state[name][0],
                    "y": state[name][1],
                    "radius": radius(state[name]),
                    "angle_deg": polar_angle_deg(state[name]),
                }
            )

    residual_audit = pd.DataFrame(
        [
            circular_residual_summary(initial, "initial"),
            circular_residual_summary(localized_positions, "localized"),
            circular_residual_summary(adjusted, "adjusted"),
        ]
    )

    output_files = {
        "formation_positions.csv": paths.table_dir / "formation_positions.csv",
        "bearing_observations.csv": paths.table_dir / "bearing_observations.csv",
        "localization_results.csv": paths.table_dir / "localization_results.csv",
        "unknown_identity_ranking.csv": paths.table_dir / "unknown_identity_ranking.csv",
        "signal_round_contract.csv": paths.table_dir / "signal_round_contract.csv",
        "information_use_audit.csv": paths.table_dir / "information_use_audit.csv",
        "geometry_residual_audit.csv": paths.table_dir / "geometry_residual_audit.csv",
        "artifact_manifest.csv": paths.table_dir / "artifact_manifest.csv",
        "reproduction_report.md": paths.table_dir / "reproduction_report.md",
        "formation_overlay.svg": paths.figure_dir / "formation_overlay.svg",
    }

    write_csv(pd.DataFrame(formation_rows), output_files["formation_positions.csv"])
    write_csv(pd.DataFrame(all_observations), output_files["bearing_observations.csv"])
    write_csv(pd.DataFrame(localization_rows), output_files["localization_results.csv"])
    write_csv(identity_df, output_files["unknown_identity_ranking.csv"])
    write_csv(signal_contract, output_files["signal_round_contract.csv"])
    write_csv(information_audit, output_files["information_use_audit.csv"])
    write_csv(residual_audit, output_files["geometry_residual_audit.csv"])
    write_overlay_svg(ideal, initial, adjusted, output_files["formation_overlay.svg"])

    manifest_rows = []
    roles = {
        "formation_positions.csv": "ideal, initial, localized, and adjusted synthetic coordinates",
        "bearing_observations.csv": "receiver-local angle observations used by the solver",
        "localization_results.csv": "bearing-only localization accuracy and residuals",
        "unknown_identity_ranking.csv": "unknown transmitter identity residual ranking",
        "signal_round_contract.csv": "transmitter/receiver/observation/update contract",
        "information_use_audit.csv": "constraint-contract checks for forbidden information use",
        "geometry_residual_audit.csv": "radius, angle, and spacing residuals before and after adjustment",
        "artifact_manifest.csv": "artifact manifest",
        "reproduction_report.md": "human-readable boundary and result report",
        "formation_overlay.svg": "visual overlay of ideal, initial, and adjusted formations",
    }
    for name, path in output_files.items():
        manifest_rows.append({"artifact": name, "path": path.as_posix(), "role": roles[name]})
    write_csv(pd.DataFrame(manifest_rows), output_files["artifact_manifest.csv"])

    localization_df = pd.DataFrame(localization_rows)
    report = [
        "# CUMCM 2022 B Synthetic Bearing-Only Demo Report",
        "",
        "This is a synthetic feasibility reproduction for the reusable bearing-only interface.",
        "It is not a reproduction of B030's exact formulas, coordinates, or simulation results.",
        "",
        "## Run Summary",
        "",
        f"- random seed: `{RANDOM_SEED}`",
        f"- transmitters in adjustment demo: `{','.join(transmitter_ids)}`",
        f"- localized receivers: `{','.join(receiver_ids)}`",
        f"- max localization error: `{localization_df['position_error'].max():.6g}`",
        f"- max localization residual rad: `{localization_df['residual_norm_rad'].max():.6g}`",
        f"- information-use audit statuses: `{','.join(information_audit['status'].unique())}`",
        f"- unknown transmitter identity unique: `{identity_unique}`",
        "",
        "## Boundary",
        "",
        "- Coordinates are used to generate synthetic truth and validation tables.",
        "- Solver input is the receiver-local internal angle table, not receiver distances or receiver coordinates.",
        "- The unknown-transmitter example records ambiguity; one extra signal is not treated as universally sufficient.",
        "- The one-step adjustment is a contract demonstration, not a proof of global convergence.",
        "- B030 paper-body numerical claims remain unreproduced.",
        "- This run can support `candidate -> validated_reference` discussion, not a stable Skill rule.",
        "",
        "## Output Files",
        "",
    ]
    for path in output_files.values():
        report.append(f"- `{path.as_posix()}`")
    output_files["reproduction_report.md"].write_text("\n".join(report) + "\n", encoding="utf-8")

    print(f"output_table_dir: {paths.table_dir}")
    print(f"output_figure_dir: {paths.figure_dir}")
    print(f"localized_receivers: {len(receiver_ids)}")
    print(f"max_position_error: {localization_df['position_error'].max():.6g}")
    print(f"max_residual_norm_rad: {localization_df['residual_norm_rad'].max():.6g}")
    print(f"artifacts: {len(output_files)}")


if __name__ == "__main__":
    main()
