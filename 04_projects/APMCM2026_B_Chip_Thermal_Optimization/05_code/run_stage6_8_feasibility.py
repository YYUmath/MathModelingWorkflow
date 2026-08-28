from pathlib import Path
import json
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from feasibility_models import (
    PolynomialRidge,
    RBFRidge,
    minmax_regret_index,
    normalize_objectives,
    pareto_mask,
    simplex_weights,
)


SEED = 20260613
PROJECT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT / "07_tables"
FIGURE_DIR = PROJECT / "06_figures"
AUDIT_DIR = PROJECT / "09_audit"
SOURCE_XLSX = Path(
    "E:/亚太杯/2026年第十六届APMCM 亚太地区大学生数学建模竞赛（中文赛项）赛题发布/"
    "B题 高性能芯片热管理系统的优化问题/附件/"
    "附件 2：不同结构参数下无量纲的热阻、压降和温度非均匀性结果数据.xlsx"
)

FEATURES = ["pin_width_ratio", "manifold_depth_ratio", "pin_rows"]
TARGETS = ["thermal_resistance", "pressure_drop", "temperature_nonuniformity"]
TARGET_LABELS = {
    "thermal_resistance": "R",
    "pressure_drop": "P",
    "temperature_nonuniformity": "U",
}


def load_data():
    raw = pd.read_excel(SOURCE_XLSX, header=1)
    raw.columns = [
        "sample_id",
        "pin_width_ratio",
        "manifold_depth_ratio",
        "pin_rows",
        "thermal_resistance",
        "pressure_drop",
        "temperature_nonuniformity",
    ]
    return raw, raw.loc[raw["pin_rows"] > 0].copy()


def model_factories():
    factories = {
        "poly2": lambda: PolynomialRidge(degree=2, ridge=1e-8),
        "poly3_ridge": lambda: PolynomialRidge(degree=3, ridge=1e-4),
    }
    for gamma in (0.1, 0.3, 1.0):
        for ridge in (1e-4, 1e-3, 1e-2):
            name = f"rbf_g{gamma}_r{ridge}"
            factories[name] = lambda gamma=gamma, ridge=ridge: RBFRidge(gamma=gamma, ridge=ridge)
    return factories


def metrics(y_true, y_pred, scale):
    error = y_pred - y_true
    rmse = float(np.sqrt(np.mean(error**2)))
    mae = float(np.mean(np.abs(error)))
    denominator = float(np.sum((y_true - y_true.mean()) ** 2))
    r2 = 1.0 - float(np.sum(error**2)) / denominator if denominator > 0 else np.nan
    return {"rmse": rmse, "nrmse": rmse / scale, "mae": mae, "r2": r2}


def repeated_kfold_predictions(factory, x, y, repeats=8, folds=5):
    rng = np.random.default_rng(SEED)
    predictions = []
    truths = []
    for _ in range(repeats):
        indices = rng.permutation(len(x))
        for fold_indices in np.array_split(indices, folds):
            train_indices = np.setdiff1d(indices, fold_indices, assume_unique=True)
            model = factory().fit(x[train_indices], y[train_indices])
            predictions.extend(model.predict(x[fold_indices]))
            truths.extend(y[fold_indices])
    return np.asarray(truths), np.asarray(predictions)


def leave_integer_layer_predictions(factory, x, y):
    truths = []
    predictions = []
    rows = []
    for held_layer in (4, 6, 8):
        train = x[:, 2] != held_layer
        test = ~train
        model = factory().fit(x[train], y[train])
        layer_prediction = model.predict(x[test])
        truths.extend(y[test])
        predictions.extend(layer_prediction)
        rows.append((held_layer, y[test], layer_prediction))
    return np.asarray(truths), np.asarray(predictions), rows


def compare_models(data):
    x = data[FEATURES].to_numpy(float)
    factories = model_factories()
    comparison_rows = []
    layer_rows = []
    selected = {}
    fitted = {}

    for target in TARGETS:
        y = data[target].to_numpy(float)
        scale = float(y.max() - y.min())
        target_rows = []
        for name, factory in factories.items():
            cv_true, cv_pred = repeated_kfold_predictions(factory, x, y)
            layer_true, layer_pred, layers = leave_integer_layer_predictions(factory, x, y)
            cv = metrics(cv_true, cv_pred, scale)
            layer = metrics(layer_true, layer_pred, scale)
            score = cv["nrmse"] + 1.5 * layer["nrmse"]
            row = {
                "target": target,
                "model": name,
                "cv_rmse": cv["rmse"],
                "cv_nrmse": cv["nrmse"],
                "cv_mae": cv["mae"],
                "cv_r2": cv["r2"],
                "leave_layer_rmse": layer["rmse"],
                "leave_layer_nrmse": layer["nrmse"],
                "leave_layer_mae": layer["mae"],
                "leave_layer_r2": layer["r2"],
                "selection_score": score,
            }
            comparison_rows.append(row)
            target_rows.append(row)
            for held_layer, truth, prediction in layers:
                layer_metric = metrics(truth, prediction, scale)
                layer_rows.append(
                    {
                        "target": target,
                        "model": name,
                        "held_pin_rows": held_layer,
                        **layer_metric,
                    }
                )
        best = min(target_rows, key=lambda row: row["selection_score"])
        selected[target] = best["model"]
        fitted[target] = factories[best["model"]]().fit(x, y)

    baseline = {
        target: factories["poly2"]().fit(x, data[target].to_numpy(float))
        for target in TARGETS
    }
    return (
        pd.DataFrame(comparison_rows),
        pd.DataFrame(layer_rows),
        selected,
        fitted,
        baseline,
    )


def predict_objectives(models, x):
    return np.column_stack([models[target].predict(x) for target in TARGETS])


def build_candidate_grid(models, baseline_models, data):
    a_values = np.linspace(0.1, 0.3, 31)
    b_values = np.linspace(3.0, 4.5, 25)
    candidates = np.array(
        [[a, b, float(n)] for n in range(2, 11) for a in a_values for b in b_values],
        dtype=float,
    )
    prediction = predict_objectives(models, candidates)
    baseline_prediction = predict_objectives(baseline_models, candidates)
    ranges = data[TARGETS].max().to_numpy(float) - data[TARGETS].min().to_numpy(float)
    disagreement = np.abs(prediction - baseline_prediction) / ranges
    odd_layer = (candidates[:, 2] % 2 == 1).astype(float)
    risk_score = disagreement.mean(axis=1) + 0.5 * odd_layer
    risk_penalty = disagreement * ranges * 0.25
    conservative_objectives = prediction + risk_penalty
    mask = pareto_mask(conservative_objectives)
    columns = FEATURES + TARGETS
    frame = pd.DataFrame(np.column_stack([candidates, prediction]), columns=columns)
    frame["model_disagreement"] = disagreement.mean(axis=1)
    frame["odd_layer"] = odd_layer.astype(int)
    frame["risk_score"] = risk_score
    frame["pareto"] = mask.astype(int)
    return frame, conservative_objectives, mask


def choose_designs(candidate_frame, conservative_objectives, pareto):
    pareto_frame = candidate_frame.loc[pareto].reset_index(drop=True)
    pareto_objectives = conservative_objectives[pareto]
    normalized = normalize_objectives(pareto_objectives)
    balanced_index = int(np.argmin(np.linalg.norm(normalized, axis=1)))
    weights = simplex_weights(21)
    robust_index, regrets = minmax_regret_index(pareto_objectives, weights)
    pareto_frame["max_regret"] = regrets
    pareto_frame["balanced"] = 0
    pareto_frame["preference_robust"] = 0
    pareto_frame.loc[balanced_index, "balanced"] = 1
    pareto_frame.loc[robust_index, "preference_robust"] = 1
    return pareto_frame, weights


def structural_perturbation(models, designs, runs=2500):
    rng = np.random.default_rng(SEED)
    records = []
    for design_name, row in designs.items():
        base = row[FEATURES].to_numpy(float)
        sampled_a = np.clip(rng.normal(base[0], 0.01, runs), 0.1, 0.3)
        sampled_b = np.clip(rng.normal(base[1], 0.075, runs), 3.0, 4.5)
        sampled_n = rng.choice(
            np.clip(np.array([base[2] - 1, base[2], base[2] + 1]), 2, 10),
            size=runs,
            p=[0.1, 0.8, 0.1],
        )
        sampled = np.column_stack([sampled_a, sampled_b, sampled_n])
        objectives = predict_objectives(models, sampled)
        for target_index, target in enumerate(TARGETS):
            values = objectives[:, target_index]
            records.append(
                {
                    "design": design_name,
                    "target": target,
                    "mean": float(values.mean()),
                    "std": float(values.std()),
                    "p05": float(np.quantile(values, 0.05)),
                    "p50": float(np.quantile(values, 0.50)),
                    "p95": float(np.quantile(values, 0.95)),
                    "worst": float(values.max()),
                }
            )
    return pd.DataFrame(records)


def save_figures(comparison, pareto_frame, stability):
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)

    best_rows = comparison.loc[comparison.groupby("target")["selection_score"].idxmin()]
    fig, axis = plt.subplots(figsize=(8, 4.5))
    positions = np.arange(len(best_rows))
    axis.bar(positions - 0.18, best_rows["cv_nrmse"], width=0.36, label="Repeated CV")
    axis.bar(positions + 0.18, best_rows["leave_layer_nrmse"], width=0.36, label="Leave-layer")
    axis.set_xticks(positions, [TARGET_LABELS[target] for target in best_rows["target"]])
    axis.set_ylabel("Normalized RMSE")
    axis.set_title("Selected surrogate validation")
    axis.legend()
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "stage6_8_surrogate_validation.png", dpi=180)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(7, 5))
    scatter = axis.scatter(
        pareto_frame["thermal_resistance"],
        pareto_frame["pressure_drop"],
        c=pareto_frame["temperature_nonuniformity"],
        s=25 + 25 * pareto_frame["odd_layer"],
        cmap="viridis",
        alpha=0.8,
    )
    axis.set_xlabel("Dimensionless thermal resistance")
    axis.set_ylabel("Dimensionless pressure drop")
    axis.set_title("Feasibility Pareto set")
    fig.colorbar(scatter, ax=axis, label="Temperature nonuniformity")
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "stage6_8_pareto_feasibility.png", dpi=180)
    plt.close(fig)

    pivot = stability.pivot(index="target", columns="design", values="std")
    fig, axis = plt.subplots(figsize=(8, 4.5))
    pivot.plot.bar(ax=axis)
    axis.set_ylabel("Predicted standard deviation")
    axis.set_title("Structural perturbation stability")
    axis.tick_params(axis="x", rotation=0)
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / "stage6_8_structural_stability.png", dpi=180)
    plt.close(fig)


def main():
    started = time.perf_counter()
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)

    raw, data = load_data()
    comparison, layers, selected, fitted, baseline = compare_models(data)
    candidates, conservative, pareto = build_candidate_grid(fitted, baseline, data)
    pareto_frame, weights = choose_designs(candidates, conservative, pareto)
    balanced = pareto_frame.loc[pareto_frame["balanced"] == 1].iloc[0]
    robust = pareto_frame.loc[pareto_frame["preference_robust"] == 1].iloc[0]
    designs = {"balanced": balanced, "preference_robust": robust}
    stability = structural_perturbation(fitted, designs)

    comparison.to_csv(TABLE_DIR / "stage6_8_surrogate_model_comparison.csv", index=False)
    layers.to_csv(TABLE_DIR / "stage6_8_leave_integer_layer_validation.csv", index=False)
    candidates.to_csv(TABLE_DIR / "stage6_8_candidate_grid_predictions.csv", index=False)
    pareto_frame.to_csv(TABLE_DIR / "stage6_8_pareto_candidates.csv", index=False)
    stability.to_csv(TABLE_DIR / "stage6_8_structural_perturbation_summary.csv", index=False)
    pd.DataFrame(weights, columns=["w_R", "w_P", "w_U"]).to_csv(
        TABLE_DIR / "stage6_8_weight_simplex.csv", index=False
    )
    pd.DataFrame([balanced, robust], index=["balanced", "preference_robust"]).to_csv(
        TABLE_DIR / "stage6_8_selected_designs.csv"
    )
    save_figures(comparison, pareto_frame, stability)

    report = {
        "seed": SEED,
        "source_rows": int(len(raw)),
        "modeled_rows": int(len(data)),
        "selected_models": selected,
        "candidate_count": int(len(candidates)),
        "pareto_count": int(len(pareto_frame)),
        "odd_pareto_count": int(pareto_frame["odd_layer"].sum()),
        "balanced_design": balanced[FEATURES + TARGETS + ["risk_score"]].to_dict(),
        "preference_robust_design": robust[FEATURES + TARGETS + ["risk_score", "max_regret"]].to_dict(),
        "runtime_seconds": time.perf_counter() - started,
    }
    (AUDIT_DIR / "stage6_8_feasibility_run.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
