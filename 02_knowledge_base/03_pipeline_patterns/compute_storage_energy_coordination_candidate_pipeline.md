---
pattern_id: compute_storage_energy_coordination_candidate_pipeline
source_case: 02_knowledge_base/01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md
source_paper: project:HuaShuCup2026_C_CalcPowerCoordination
official_problem_statement: 04_projects/HuaShuCup2026_C_CalcPowerCoordination/01_problem_understanding/official_attachment1_constraint_contract.md
task_tags: forecasting; scheduling; carbon_aware_optimization; storage_optimization; scenario_analysis
model_tags: gradient_boosting; list_scheduling; marginal_energy_accounting; LP; epsilon_constraint; decomposition
data_tags: task_arrivals; GPU_capacity; network_latency; electricity_price; carbon_intensity; renewable_output; SOC
domain_tags: data_center; compute_power_coordination; energy_storage
transferability: medium-high
risk_of_blind_imitation: medium-high
maturity: candidate
evidence_count: 1
---

# Compute-Storage-Energy Coordination Candidate Pipeline

## Pipeline

```text
chronological workload data
-> forecast baselines, validation and final refit
-> task-level SLA/deadline/capacity feasible set
-> task-side carbon-aware scheduling under fixed-storage accounting
-> energy-side LP with terminal SOC recovery
-> task-candidate / energy-LP decomposition
-> perturbation and carbon-budget boundary audit
-> concentrated contribution and solver-evidence package
```

## Why It Is Candidate Only

Only one case supports the full chain. Judge feedback strengthens the diagnosis but does not add an independent source case. The exact PUE mapping, accounting and solver route require problem-specific reconstruction.

## Mandatory Gates

1. Verify which tasks are flexible and whether real-time tasks start at arrival.
2. Compare the forecast with naive baselines, decompose error and state downstream use.
3. Verify whether total purchase includes grid charging before marginal settlement.
4. Define terminal SOC feasibility before comparing baselines.
5. Label candidate search as a local feasible route unless global optimality is proven.
6. Retain failed scenarios and small exact benchmarks.
7. Match convergence evidence to solver type and preserve multiple seeds for heuristics.
8. Add a cross-module contribution table under explicit comparators.
9. Lock manuscript numbers to final artifacts and render the final PDF for residual and clarity checks.

## External Feedback Status

Judge feedback supports the coherent model system, two-stage scheduling and small exact validation. It also identifies prediction, strategy-accuracy, convergence and presentation gaps. Maturity remains `candidate` and evidence count remains 1.
