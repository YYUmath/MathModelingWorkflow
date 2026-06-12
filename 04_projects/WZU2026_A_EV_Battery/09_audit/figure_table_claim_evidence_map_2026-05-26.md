# WZU2026 A Figure/Table Claim-Evidence Map

- Created: 2026-05-26
- Project: `WZU2026_A_EV_Battery`
- Related general reference: `02_knowledge_base/06_general_presentation/figure_table_claim_evidence_map_seed.md`
- Boundary: this map records existing project evidence and remaining traceability gaps.

## 1. Figure Evidence Map

| Figure | Path | Supported claim | Data source | Boundary |
|---|---|---|---|---|
| final Q1 coupling figure | `06_figures/final_q1_coupling_3d_L0_L200.png`; `.svg` | capacity, mass, and energy-limit coupling should be considered jointly | Q1 model outputs | depends on selected standard branch and scenario assumptions |
| final Q1 Pareto tradeoff | `06_figures/final_q1_pareto_3d_tradeoff.png`; `.svg` | cost, range, and compliance objectives conflict | Q1 Pareto table | Pareto result is not a universal optimum |
| final Q2 parallel coordinates | `06_figures/final_q2_six_objective_pareto_parallel.png`; `.svg` | SUV capacity choices require multi-objective comparison | Q2 Pareto outputs | weights or representative choices must be explained |
| final Q2 capacity interval | `06_figures/final_q2_capacity_interval_demo.png`; `.svg` | feasible capacity should be presented as interval under scenarios | Q2 interval tables | interval is scenario-dependent |
| final Q3 sensitivity matrix | `06_figures/final_q3_sensitivity_matrix.png`; `.svg` | key parameters influence recommended capacity and cost | Q3 sensitivity table | single-factor sensitivity does not prove causal dominance |
| final Q3 robustness distribution | `06_figures/final_q3_robustness_distribution.png`; `.svg` | recommendations should be bounded by perturbation results | Q3 robustness samples/summary | simulation robustness is not real-world validation |
| final Q3 technology capacity gain | `06_figures/final_q3_technology_capacity_gain.png`; `.svg` | lightweighting packages can shift capacity lower bounds | Q3 technology-gain table | package values are scenario assumptions |

## 2. Table Evidence Map

| Table | Path | Supported claim | Boundary |
|---|---|---|---|
| Q1 policy candidates | `07_tables/q1_clean_policy_candidates.csv` | policy-compliance candidate screening | uses model assumptions |
| Q1 recommendations | `07_tables/q1_clean_recommendations.csv` | recommended Q1 capacity choices | scenario-dependent |
| Q2 SUV capacity intervals | `07_tables/q2_clean_suv_capacity_intervals.csv` | medium SUV capacity range under scenario assumptions | not an empirical vehicle result |
| Q2 optimal capacities | `07_tables/q2_clean_optimal_capacities.csv` | representative Q2 choices | selection criteria must be stated |
| Q3 sensitivity | `07_tables/q3_final_sensitivity.csv` | parameter influence directions | single-factor analysis |
| Q3 robustness summary | `07_tables/q3_final_robustness_summary.csv` | perturbation stability of capacity choices | sampled scenario space only |
| Q3 technology gain | `07_tables/q3_final_technology_gain.csv` | technology-package capacity effect | package-level scenario, not factual ranking |
| Q3 decision mapping | `07_tables/q3_final_decision_mapping.csv` | model outputs can feed final recommendations | recommendations still require source evidence |

## 3. Claim-Evidence Risks

| Risk | Example | Required repair |
|---|---|---|
| figure used as decoration | Pareto plot shown without explaining selection rule | add representative-selection sentence and table reference |
| scenario result overstated | capacity interval written as true market value | add scenario parameter boundary |
| technology ranking overclaimed | package comparison written as factual technology superiority | state that packages are scenario bundles |
| robustness overclaimed | perturbation result written as empirical validation | state perturbation range and sample basis |

## 4. Completion Needed

This map is sufficient as a project evidence seed. It still needs:

1. producing-script column verified for every figure and table;
2. exact paper section/paragraph location for each artifact;
3. one rejected or revised figure/table as a negative example.
