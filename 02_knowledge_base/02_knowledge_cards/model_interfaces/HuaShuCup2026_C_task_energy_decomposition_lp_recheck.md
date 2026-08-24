---
card_id: HuaShuCup2026_C_task_energy_decomposition_lp_recheck
source_material: project:HuaShuCup2026_C_CalcPowerCoordination
source_case: 02_knowledge_base/01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md
evidence_source: 07_tables/q4_joint/q4_joint_reference_comparison.csv; 07_tables/q4_scenarios/q4_scenario_comparison.csv; 05_code/run_q4_joint_coordinator.py
knowledge_type: model_interface
task_tags: joint_optimization; compute_energy_coordination; scenario_analysis; carbon_budget
model_tags: decomposition; candidate_search; energy_LP; feasibility_recheck; epsilon_constraint
data_tags: task_arrivals; latency; PUE; electricity_price; carbon_intensity; renewable_output; SOC
domain_tags: data_center; energy_storage; power_system
recommended_views: optimization_view; model_interface_view; robustness_view; writing_view
pipeline_position: task_candidate_to_energy_LP_recheck
input_type: task candidates and a deterministic energy subproblem
output_type: feasible joint strategy with scenario-dependent limits
transferability: medium-high
risk_of_blind_imitation: medium-high
---

# Task-Energy Decomposition With LP Recheck

## Core Reusable Experience

When a full coupled MILP is impractical, keep hard task feasibility in the candidate generator and solve the energy balance for every candidate.

```text
construct SLA/deadline/capacity-feasible task candidate
-> map AI IT load through PUE to facility load
-> solve energy LP with terminal SOC return
-> accept only if objective improves and every audit passes
```

## Applicable Conditions

- Task decisions are combinatorial with a manageable neighborhood.
- The conditional energy problem is linear or convex.
- Exact global optimality is not required or cannot be proven at scale.

## Unsuitable Conditions

- Nonconvex task-energy physics cannot be isolated.
- Exact global solution is mandatory and a full solver is feasible.

## Reusable Parts

1. Make facility-load mapping, PUE and units explicit.
2. Treat the energy LP as a feasibility and accounting oracle.
3. Report carbon-budget infeasibility as a condition-specific boundary.
4. Compare the initial and accepted joint solutions under the same hard constraints.

## Non-Reusable Parts And Risk

The neighborhood, candidate count and scenario thresholds are project-specific. Candidate search plus exact conditional LP is still a heuristic for the coupled problem, not a global-optimality proof.

## Reproduction Suggestions

Maintain a candidate log with changed tasks, energy-LP status, objectives, terminal SOC, rejection reason and solver evidence. Pair it with a cross-module contribution table.
