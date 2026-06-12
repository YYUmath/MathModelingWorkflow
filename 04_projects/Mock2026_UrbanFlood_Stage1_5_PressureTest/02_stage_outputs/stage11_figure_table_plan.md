# Stage 11 Figure and Table Plan

Skill: `visualization-designer`

## 1. Figure and Table Claim-Evidence Map

| Figure/Table | Purpose | Data source | Code path | Paper location | Supported conclusion | Risk or limitation |
|---|---|---|---|---|---|---|
| `ponding_depth_curves.png` | Show time-varying ponding depth | `baseline_ponding_timeseries.csv` | `05_code/run_all.py` | Q2 result section | B and F have highest peak depth and longer ponding | Synthetic recurrence ignores pipe network hydraulics |
| `risk_ranking.png` | Show risk index ranking | `baseline_risk_ranking.csv` | `05_code/run_all.py` | Q1 result section | B and F are severe risk cells; C and A are high risk | Weight choices are synthetic |
| `scenario_comparison.png` | Compare emergency scenarios | `scenario_comparison.csv` | `05_code/run_all.py` | Q4 result section | Optimized combined plan has lowest residual risk | Resource effects are assumed |
| Risk ranking table | Provide numeric risk values | `baseline_risk_ranking.csv` | `05_code/run_all.py` | Q1 table | Risk grades and drivers | Synthetic thresholds |
| Allocation table | Show resource placement | `resource_allocation_plan.csv` | `05_code/run_all.py` | Q3 table | Optimized plan reallocates one pump from F to A compared with greedy | Limited resource-effect model |
| Scenario table | Support final recommendation | `scenario_comparison.csv` | `05_code/run_all.py` | Q4 table | Combined optimization reduces synthetic risk by 30.75% | Not real city validation |

## 2. Style Plan

- Use restrained colors and simple axes.
- Keep all figures reproducible from `run_all.py`.
- Avoid map-style claims because no geographic base map is provided.
- Use tables for exact values and figures for pattern explanation.

## Stage 11 Checkpoint

Decision: Accepted.

Reason: Every figure/table has purpose, data source, code path, paper location, supported conclusion, and limitation.
