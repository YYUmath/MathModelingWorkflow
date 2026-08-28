from pathlib import Path
import json
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from feasibility_models import (
    conservative_objectives,
    incremental_pareto_mask,
    minmax_regret_index,
    normalize_objectives,
    simplex_weights,
)
from run_stage6_8_feasibility import (
    FEATURES,
    SEED,
    TARGETS,
    TARGET_LABELS,
    compare_models,
    load_data,
    predict_objectives,
)


PROJECT = Path(__file__).resolve().parents[1]
FIGURE_DIR = PROJECT / "06_figures"
TABLE_DIR = PROJECT / "07_tables"
AUDIT_DIR = PROJECT / "09_audit"


def candidate_grid(a_count, b_count):
    a_values = np.linspace(0.1, 0.3, a_count)
    b_values = np.linspace(3.0, 4.5, b_count)
    return np.array(
        [[a, b, float(n)] for n in range(2, 11) for a in a_values for b in b_values],
        dtype=float,
    )


def selected_leave_layer_error(comparison):
    selected = comparison.loc[comparison.groupby("target")["selection_score"].idxmin()]
    return np.array(
        [
            float(selected.loc[selected["target"] == target, "leave_layer_nrmse"].iloc[0])
            for target in TARGETS
        ]
    )


def evaluate_candidates(
    candidates,
    models,
    baseline_models,
    ranges,
    leave_error,
    disagreement_weight=0.25,
    odd_weight=1.0,
):
    prediction = predict_objectives(models, candidates)
    baseline_prediction = predict_objectives(baseline_models, candidates)
    odd = (candidates[:, 2] % 2 == 1).astype(float)
    adjusted, risk = conservative_objectives(
        prediction,
        baseline_prediction,
        ranges,
        odd,
        leave_error,
        disagreement_weight=disagreement_weight,
        odd_weight=odd_weight,
    )
    pareto = incremental_pareto_mask(adjusted)
    frame = pd.DataFrame(np.column_stack([candidates, prediction]), columns=FEATURES + TARGETS)
    frame["odd_layer"] = odd.astype(int)
    frame["risk_score"] = risk
    frame["pareto"] = pareto.astype(int)
    return frame, adjusted, pareto


def choose_designs(frame, adjusted, pareto, weight_resolution=41):
    front = frame.loc[pareto].reset_index(drop=True)
    front_adjusted = adjusted[pareto]
    normalized = normalize_objectives(front_adjusted)
    balanced_index = int(np.argmin(np.linalg.norm(normalized, axis=1)))
    weights = simplex_weights(weight_resolution)
    robust_index, regrets = minmax_regret_index(front_adjusted, weights)
    front["max_regret"] = regrets
    front["balanced"] = 0
    front["preference_robust"] = 0
    front.loc[balanced_index, "balanced"] = 1
    front.loc[robust_index, "preference_robust"] = 1
    return front, front_adjusted, weights


def response_surface_effects(models):
    records = []
    settings = {
        "pin_width_ratio": np.linspace(0.1, 0.3, 81),
        "manifold_depth_ratio": np.linspace(3.0, 4.5, 81),
        "pin_rows": np.arange(2, 11, dtype=float),
    }
    base = np.array([0.2, 3.75, 6.0])
    for feature_index, (feature, values) in enumerate(settings.items()):
        points = np.tile(base, (len(values), 1))
        points[:, feature_index] = values
        prediction = predict_objectives(models, points)
        for target_index, target in enumerate(TARGETS):
            target_values = prediction[:, target_index]
            differences = np.diff(target_values)
            nonzero_signs = np.sign(differences[np.abs(differences) > 1e-10])
            turning_points = int(np.sum(nonzero_signs[1:] != nonzero_signs[:-1])) if len(nonzero_signs) > 1 else 0
            correlation = float(np.corrcoef(values, target_values)[0, 1])
            for value, result in zip(values, target_values):
                records.append(
                    {
                        "feature": feature,
                        "feature_value": value,
                        "target": target,
                        "prediction": result,
                        "relative_to_first": result / target_values[0] - 1.0,
                        "correlation": correlation,
                        "turning_points": turning_points,
                    }
                )
    return pd.DataFrame(records)


def response_surface_effect_summary(effects):
    records = []
    for (feature, target), group in effects.groupby(["feature", "target"], sort=False):
        ordered = group.sort_values("feature_value")
        minimum = ordered.loc[ordered["prediction"].idxmin()]
        maximum = ordered.loc[ordered["prediction"].idxmax()]
        records.append(
            {
                "feature": feature,
                "target": target,
                "start_prediction": ordered.iloc[0]["prediction"],
                "end_prediction": ordered.iloc[-1]["prediction"],
                "minimum_prediction": minimum["prediction"],
                "minimum_at": minimum["feature_value"],
                "maximum_prediction": maximum["prediction"],
                "maximum_at": maximum["feature_value"],
                "correlation": ordered.iloc[0]["correlation"],
                "turning_points": int(ordered.iloc[0]["turning_points"]),
            }
        )
    return pd.DataFrame(records)


def grid_convergence(models, baseline, ranges, leave_error):
    records = []
    final = None
    for a_count, b_count in ((21, 17), (31, 25), (41, 33)):
        grid = candidate_grid(a_count, b_count)
        frame, adjusted, pareto = evaluate_candidates(grid, models, baseline, ranges, leave_error)
        front, _, _ = choose_designs(frame, adjusted, pareto)
        for design_name, flag in (("balanced", "balanced"), ("preference_robust", "preference_robust")):
            row = front.loc[front[flag] == 1].iloc[0]
            records.append(
                {
                    "a_count": a_count,
                    "b_count": b_count,
                    "candidate_count": len(grid),
                    "pareto_count": len(front),
                    "design": design_name,
                    **row[FEATURES + TARGETS + ["risk_score", "max_regret"]].to_dict(),
                }
            )
        final = (frame, adjusted, pareto, front)
    return pd.DataFrame(records), final


def risk_sensitivity(candidates, models, baseline, ranges, leave_error):
    records = []
    for disagreement_weight in (0.0, 0.25, 0.5, 1.0):
        for odd_weight in (0.0, 1.0, 2.0, 3.0):
            frame, adjusted, pareto = evaluate_candidates(
                candidates,
                models,
                baseline,
                ranges,
                leave_error,
                disagreement_weight=disagreement_weight,
                odd_weight=odd_weight,
            )
            front, _, _ = choose_designs(frame, adjusted, pareto)
            for design_name in ("balanced", "preference_robust"):
                row = front.loc[front[design_name] == 1].iloc[0]
                records.append(
                    {
                        "disagreement_weight": disagreement_weight,
                        "odd_weight": odd_weight,
                        "design": design_name,
                        "pareto_count": len(front),
                        **row[FEATURES + TARGETS + ["risk_score", "max_regret"]].to_dict(),
                    }
                )
    return pd.DataFrame(records)


def weight_analysis(front, adjusted):
    convergence = []
    for resolution in (11, 21, 41, 61):
        weights = simplex_weights(resolution)
        index, regrets = minmax_regret_index(adjusted, weights)
        row = front.iloc[index]
        convergence.append(
            {
                "resolution": resolution,
                "weight_count": len(weights),
                **row[FEATURES + TARGETS + ["risk_score"]].to_dict(),
                "max_regret": float(regrets[index]),
            }
        )
    weights = simplex_weights(61)
    normalized = normalize_objectives(adjusted)
    losses = normalized @ weights.T
    winners = np.argmin(losses, axis=0)
    regions = pd.DataFrame(weights, columns=["w_R", "w_P", "w_U"])
    regions["winner_index"] = winners
    regions["winner_pin_rows"] = front.iloc[winners]["pin_rows"].to_numpy()
    regions["winner_odd_layer"] = front.iloc[winners]["odd_layer"].to_numpy()
    summary = (
        regions.groupby(["winner_pin_rows", "winner_odd_layer"])
        .size()
        .rename("weight_count")
        .reset_index()
    )
    summary["weight_share"] = summary["weight_count"] / len(regions)
    return pd.DataFrame(convergence), regions, summary


def multi_level_stability(models, designs, runs=4000):
    levels = {
        "low": (0.005, 0.0375, 0.05),
        "medium": (0.010, 0.0750, 0.10),
        "high": (0.020, 0.1500, 0.20),
    }
    records = []
    for level_index, (level, (sigma_a, sigma_b, side_probability)) in enumerate(levels.items()):
        rng = np.random.default_rng(SEED + level_index)
        for design_name, row in designs.items():
            base = row[FEATURES].to_numpy(float)
            a = np.clip(rng.normal(base[0], sigma_a, runs), 0.1, 0.3)
            b = np.clip(rng.normal(base[1], sigma_b, runs), 3.0, 4.5)
            n = rng.choice(
                np.clip(np.array([base[2] - 1, base[2], base[2] + 1]), 2, 10),
                size=runs,
                p=[side_probability, 1 - 2 * side_probability, side_probability],
            )
            values = predict_objectives(models, np.column_stack([a, b, n]))
            for target_index, target in enumerate(TARGETS):
                result = values[:, target_index]
                records.append(
                    {
                        "level": level,
                        "design": design_name,
                        "target": target,
                        "sigma_a": sigma_a,
                        "sigma_b": sigma_b,
                        "side_probability_n": side_probability,
                        "mean": float(result.mean()),
                        "std": float(result.std()),
                        "p95": float(np.quantile(result, 0.95)),
                        "worst": float(result.max()),
                    }
                )
    return pd.DataFrame(records)


def operating_scenarios():
    return pd.DataFrame(
        [
            ["inlet_flow", "increase", "usually decreases", "increases strongly", "may improve if distribution remains balanced", "mechanism-only"],
            ["inlet_temperature", "increase", "absolute junction temperature rises; dimensionless trend uncertain", "property-dependent", "property-dependent", "mechanism-only"],
            ["heat_source", "increase", "temperature rise approximately increases under linear conduction", "weak direct effect if properties fixed", "hot-spot risk increases", "mechanism-only"],
        ],
        columns=["scenario", "change", "thermal_resistance_effect", "pressure_drop_effect", "nonuniformity_effect", "evidence_level"],
    )


def save_figures(effects, comparison, front, regions, stability):
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(3, 3, figsize=(12, 9))
    for row_index, feature in enumerate(FEATURES):
        for column_index, target in enumerate(TARGETS):
            subset = effects[(effects["feature"] == feature) & (effects["target"] == target)]
            axes[row_index, column_index].plot(subset["feature_value"], subset["prediction"], color="#2F6690")
            axes[row_index, column_index].set_title(f"{feature} -> {TARGET_LABELS[target]}")
            axes[row_index, column_index].grid(alpha=0.25)
    fig.suptitle("Q2 surrogate response slices at the reference design")
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "stage10_q2_response_surface_slices.png", dpi=220)
    plt.close(fig)

    selected = comparison.loc[comparison.groupby("target")["selection_score"].idxmin()]
    fig, axis = plt.subplots(figsize=(8, 4.8))
    positions = np.arange(len(selected))
    axis.bar(positions - 0.18, selected["cv_nrmse"], 0.36, label="Repeated CV")
    axis.bar(positions + 0.18, selected["leave_layer_nrmse"], 0.36, label="Leave integer layer")
    axis.set_yscale("log")
    axis.set_xticks(positions, [TARGET_LABELS[target] for target in selected["target"]])
    axis.set_ylabel("Normalized RMSE, log scale")
    axis.set_title("Q2 selected surrogate validation")
    axis.legend()
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "stage10_q2_surrogate_validation.png", dpi=220)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    scatter = axes[0].scatter(
        front["thermal_resistance"],
        front["pressure_drop"],
        c=front["temperature_nonuniformity"],
        s=22 + 30 * front["odd_layer"],
        cmap="viridis",
        alpha=0.8,
    )
    axes[0].set_xlabel("Thermal resistance")
    axes[0].set_ylabel("Pressure drop")
    axes[0].set_title("Q3 risk-adjusted Pareto set")
    fig.colorbar(scatter, ax=axes[0], label="Temperature nonuniformity")
    axes[1].scatter(front["pin_rows"], front["risk_score"], c=front["odd_layer"], cmap="coolwarm", alpha=0.7)
    axes[1].set_xlabel("Integer pin rows")
    axes[1].set_ylabel("Risk score")
    axes[1].set_title("Observed-layer and cross-layer risk")
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "stage10_q3_pareto_risk.png", dpi=220)
    plt.close(fig)

    x = regions["w_P"] + 0.5 * regions["w_U"]
    y = np.sqrt(3) / 2 * regions["w_U"]
    fig, axis = plt.subplots(figsize=(7, 6))
    scatter = axis.scatter(x, y, c=regions["winner_pin_rows"], cmap="viridis", s=18)
    axis.plot([0, 1, 0.5, 0], [0, 0, np.sqrt(3) / 2, 0], color="black", linewidth=1)
    axis.text(-0.03, -0.03, "w_R=1", ha="right", va="top")
    axis.text(1.03, -0.03, "w_P=1", ha="left", va="top")
    axis.text(0.5, np.sqrt(3) / 2 + 0.03, "w_U=1", ha="center", va="bottom")
    axis.set_axis_off()
    axis.set_title("Q4 preferred pin rows across the weight simplex")
    fig.colorbar(scatter, ax=axis, label="Winning integer pin rows")
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "stage10_q4_weight_regions.png", dpi=220)
    plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(12, 4.5), sharey=False)
    level_order = ["low", "medium", "high"]
    for axis, target in zip(axes, TARGETS):
        subset = stability.loc[stability["target"] == target].copy()
        subset["level"] = pd.Categorical(subset["level"], categories=level_order, ordered=True)
        pivot = subset.pivot(index="level", columns="design", values="std").reindex(level_order)
        pivot.plot.bar(ax=axis, color=["#2F6690", "#D95F02"])
        axis.set_title(TARGET_LABELS[target])
        axis.set_xlabel("Disturbance level")
        axis.set_ylabel("Predicted standard deviation")
        axis.tick_params(axis="x", rotation=0)
        axis.legend(title="Design", fontsize=8)
    fig.suptitle("Q5 structural stability at multiple disturbance levels")
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "stage10_q5_multilevel_stability.png", dpi=220)
    plt.close(fig)


def artifact_manifest():
    records = []
    for folder, artifact_type in ((FIGURE_DIR, "figure"), (TABLE_DIR, "table"), (AUDIT_DIR, "audit")):
        for path in sorted(folder.glob("stage10_*")):
            records.append(
                {
                    "artifact_type": artifact_type,
                    "path": str(path.relative_to(PROJECT)),
                    "size_bytes": path.stat().st_size,
                }
            )
    return pd.DataFrame(records)


def main():
    started = time.perf_counter()
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    raw, data = load_data()
    comparison, layers, selected, models, baseline = compare_models(data)
    ranges = data[TARGETS].max().to_numpy(float) - data[TARGETS].min().to_numpy(float)
    leave_error = selected_leave_layer_error(comparison)

    effects = response_surface_effects(models)
    effect_summary = response_surface_effect_summary(effects)
    convergence, final = grid_convergence(models, baseline, ranges, leave_error)
    frame, adjusted, pareto, front = final
    front_adjusted = adjusted[pareto]
    risks = risk_sensitivity(frame[FEATURES].to_numpy(float), models, baseline, ranges, leave_error)
    weight_convergence, regions, region_summary = weight_analysis(front, front_adjusted)
    balanced = front.loc[front["balanced"] == 1].iloc[0]
    robust = front.loc[front["preference_robust"] == 1].iloc[0]
    designs = {"balanced": balanced, "preference_robust": robust}
    stability = multi_level_stability(models, designs)
    scenarios = operating_scenarios()

    outputs = {
        "stage10_q2_response_surface_effects.csv": effects,
        "stage10_q2_response_surface_effect_summary.csv": effect_summary,
        "stage10_q2_model_comparison.csv": comparison,
        "stage10_q2_leave_integer_layer_validation.csv": layers,
        "stage10_q3_grid_convergence.csv": convergence,
        "stage10_q3_risk_sensitivity.csv": risks,
        "stage10_q3_final_pareto.csv": front,
        "stage10_q3_selected_designs.csv": pd.DataFrame(
            [
                {"design": "balanced", **balanced.to_dict()},
                {"design": "preference_robust", **robust.to_dict()},
            ]
        ),
        "stage10_q4_weight_convergence.csv": weight_convergence,
        "stage10_q4_weight_regions.csv": regions,
        "stage10_q4_weight_region_summary.csv": region_summary,
        "stage10_q5_multilevel_stability.csv": stability,
        "stage10_q5_operating_scenarios.csv": scenarios,
    }
    for name, table in outputs.items():
        table.to_csv(TABLE_DIR / name, index=False)

    save_figures(effects, comparison, front, regions, stability)
    report = {
        "seed": SEED,
        "source_rows": int(len(raw)),
        "modeled_rows": int(len(data)),
        "selected_models": selected,
        "leave_layer_nrmse": dict(zip(TARGETS, leave_error)),
        "final_candidate_count": int(len(frame)),
        "final_pareto_count": int(len(front)),
        "final_odd_pareto_count": int(front["odd_layer"].sum()),
        "balanced_design": balanced[FEATURES + TARGETS + ["risk_score", "max_regret"]].to_dict(),
        "preference_robust_design": robust[FEATURES + TARGETS + ["risk_score", "max_regret"]].to_dict(),
        "runtime_seconds": time.perf_counter() - started,
    }
    (AUDIT_DIR / "stage10_formal_run.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    artifact_manifest().to_csv(AUDIT_DIR / "stage10_artifact_manifest.csv", index=False)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
