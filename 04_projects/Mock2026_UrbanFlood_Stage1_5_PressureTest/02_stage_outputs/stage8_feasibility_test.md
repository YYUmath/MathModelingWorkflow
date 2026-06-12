# Stage 8 Feasibility Test

Skills: `model-feasibility-tester`, `code-reproduction-orchestrator`

## 1. Minimal Runnable Experiment

Entrypoint:

`python 05_code/run_all.py`

The script reads synthetic CSV files, runs the water-balance recurrence, computes risk ranking, compares greedy and optimized resource allocation, and exports tables/figures.

## 2. Candidate Model Tests

| Route level | Model or algorithm | Minimal test | Input data | Output | Runtime | Stability | Result sanity | Decision |
|---|---|---|---|---|---|---|---|---|
| Baseline | Water balance + weighted risk + greedy allocation | Run full script | Synthetic cells/rain/resources | Risk and greedy scenario | Fast | Stable | Plausible | Proceed as fallback |
| Moderate innovation | Water balance + integer/enumerative allocation | Run full script | Same | Optimized combined scenario | Fast | Stable | Plausible and better than greedy | Proceed |
| High-risk | Add downstream hydraulic coupling | Not implemented | Needs topology/elevation | None | Unknown | Unknown | Data insufficient | Reject for this round |

## 3. Result Expectation Check

| Output | Expected range or behavior | Actual result | Literature/real-world reference if available | Judgment |
|---|---|---|---|---|
| Peak ponding time | Near rainfall peak | 120 min for ponding cells | Synthetic hyetograph peaks at 60-90 min and storage/drainage delays peak | Plausible |
| Severe-risk cells | High imperviousness and weak storage/capacity | B and F severe | Professional expectation: impervious low-storage cells should be vulnerable | Plausible |
| Sponge/park cell | Low risk due to low imperviousness and high storage | E low risk | Sponge-city guidance supports runoff reduction/storage role | Plausible |
| Optimized allocation | Should improve over no action and greedy | 30.75% reduction vs 27.04% greedy | No real benchmark; synthetic objective | Plausible but not real-world validated |

## 4. Generated Artifacts

| Artifact | Purpose |
|---|---|
| `07_tables/baseline_ponding_timeseries.csv` | Q2 dynamic ponding evidence |
| `07_tables/baseline_ponding_summary.csv` | Q2 peak depth/duration |
| `07_tables/baseline_risk_ranking.csv` | Q1 risk ranking |
| `07_tables/resource_allocation_plan.csv` | Q3 allocation |
| `07_tables/scenario_comparison.csv` | Q4 comparison |
| `06_figures/ponding_depth_curves.png` | Q2 mechanism visualization |
| `06_figures/risk_ranking.png` | Q1 risk visualization |
| `06_figures/scenario_comparison.png` | Q4 scenario visualization |

## 5. Recommendation

- Main route to keep: Moderate innovation route.
- Route to revise: None before Stage 9.
- Route to abandon: High-risk hydraulic coupling for this synthetic dataset.
- Fallback trigger: If resource-effect coefficients are challenged, use baseline greedy allocation and report limitation.

## Stage 8 Checkpoint

Decision: Accepted.

Reason: The minimal experiment runs, outputs are interpretable, and the moderate innovation route improves over the baseline under the synthetic objective.
