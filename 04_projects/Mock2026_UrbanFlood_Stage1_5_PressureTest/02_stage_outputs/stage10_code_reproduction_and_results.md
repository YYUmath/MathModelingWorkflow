# Stage 10 Code Reproduction and Formal Results

Skill: `code-reproduction-orchestrator`

## 1. Code Architecture

| File | Responsibility |
|---|---|
| `03_data/synthetic_cells.csv` | Synthetic drainage-cell attributes |
| `03_data/synthetic_rainfall.csv` | Synthetic 3-hour hyetograph |
| `03_data/synthetic_resources.csv` | Emergency resource definition |
| `05_code/run_all.py` | End-to-end run: mechanism, risk, allocation, scenario comparison, figures, artifact manifest |

## 2. Run Command

```bash
python 05_code/run_all.py
```

Working directory:

`04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest`

## 3. Key Results

| Scenario | Total residual risk index | Risk reduction |
|---|---:|---:|
| no_action | 3.2834 | 0.00% |
| greedy_baseline | 2.3955 | 27.04% |
| optimized_combined | 2.2739 | 30.75% |

## 4. Risk Ranking

| Cell | Max depth m | Ponding duration h | Risk index | Grade |
|---|---:|---:|---:|---|
| B_commercial | 0.1034 | 1.5 | 0.8339 | severe |
| F_station_hub | 0.1055 | 1.5 | 0.7955 | severe |
| C_low_junction | 0.0471 | 1.0 | 0.7396 | high |
| A_old_town | 0.0546 | 1.0 | 0.7114 | high |
| D_residential | 0.0000 | 0.0 | 0.2030 | low |
| E_park_sponge | 0.0000 | 0.0 | 0.0000 | low |

## 5. Task Completion Review

| Requirement | Generated artifact | Complete? | Action |
|---|---|---|---|
| Q1 risk index and grade | `baseline_risk_ranking.csv` | yes | keep |
| Q2 dynamic ponding | `baseline_ponding_timeseries.csv`, `baseline_ponding_summary.csv` | yes | keep |
| Q3 allocation plan | `resource_allocation_plan.csv` | yes | keep with synthetic-effect caveat |
| Q4 scenario comparison | `scenario_comparison.csv` | yes | keep |
| Figure support | three PNG figures | yes | audit in Stage 11.5 |

## 6. Rollback Decision

- Keep current result: yes for pressure testing.
- Tune parameters: not required before paper draft, but sensitivity is recommended in future Stage 8 extension.
- Try alternative algorithm: not required; enumerative optimization is enough for six cells.
- Simplify to baseline: only if resource-effect assumptions are rejected.
- Switch to backup route: not needed.

## Stage 10 Checkpoint

Decision: Accepted.

Reason: Code ran successfully, artifacts were generated, and outputs answer the synthetic task.
