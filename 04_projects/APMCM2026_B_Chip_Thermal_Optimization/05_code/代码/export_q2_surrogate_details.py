from itertools import combinations_with_replacement
from pathlib import Path

import numpy as np
import pandas as pd

from run_stage6_8_feasibility import FEATURES, TARGETS, compare_models, load_data


PROJECT = Path(__file__).resolve().parents[1]
TABLE_DIR = PROJECT / "07_tables"


def term_names():
    names = ["1"]
    variables = ["z_a", "z_b", "z_n"]
    for degree in range(1, 4):
        for indices in combinations_with_replacement(range(3), degree):
            names.append(" ".join(variables[index] for index in indices))
    return names


def main():
    _, data = load_data()
    comparison, _, selected, fitted, _ = compare_models(data)

    coefficient = pd.DataFrame({"term": term_names()})
    for target in TARGETS:
        model = fitted[target]
        coefficient[target] = model.coef_
    coefficient.to_csv(TABLE_DIR / "q2_poly3_ridge_coefficients.csv", index=False)

    scaler = fitted[TARGETS[0]].scaler_
    pd.DataFrame(
        {
            "feature": FEATURES,
            "mean": scaler.mean_,
            "standard_deviation": scaler.scale_,
        }
    ).to_csv(TABLE_DIR / "q2_input_standardization.csv", index=False)

    x = data[FEATURES].to_numpy(float)
    residual_rows = []
    for target in TARGETS:
        truth = data[target].to_numpy(float)
        prediction = fitted[target].predict(x)
        residual = prediction - truth
        residual_rows.append(
            {
                "target": target,
                "selected_model": selected[target],
                "train_rmse": float(np.sqrt(np.mean(residual**2))),
                "train_mae": float(np.mean(np.abs(residual))),
                "max_abs_residual": float(np.max(np.abs(residual))),
                "mean_residual": float(np.mean(residual)),
            }
        )
    pd.DataFrame(residual_rows).to_csv(TABLE_DIR / "q2_selected_model_residual_summary.csv", index=False)

    selected_rows = comparison.loc[comparison.groupby("target")["selection_score"].idxmin()].copy()
    selected_rows = selected_rows.rename(columns={"model": "selected_model"})
    selected_rows.to_csv(TABLE_DIR / "q2_selected_model_validation_summary.csv", index=False)


if __name__ == "__main__":
    main()
