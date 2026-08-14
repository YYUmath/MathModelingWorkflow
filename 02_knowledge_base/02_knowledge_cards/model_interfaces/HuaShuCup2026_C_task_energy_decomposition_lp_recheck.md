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

When all task allocation and energy variables would create an impractically large coupled MILP, keep hard task feasibility in the candidate generator and solve the energy balance exactly for every accepted candidate.

```text
construct SLA/deadline/capacity-feasible task candidate
-> map AI IT load through PUE to facility load
-> solve energy LP with SOC return constraint
-> accept only if objective improves and every audit passes
```

## Applicable Conditions

- The task side is combinatorial but has a manageable local neighborhood.
- The conditional energy side is a linear or convex program.
- Exact global optimality is not required or cannot be proven at scale.

## Unsuitable Conditions

- Task and energy variables interact through nonconvex physics that cannot be isolated.
- An exact global solution is mandatory and instance size permits a full solver.

## Reusable Parts

1. Make the facility-load mapping the explicit interface, including PUE and units.
2. Treat the LP as a feasibility/accounting oracle, not merely a post-hoc evaluator.
3. Report carbon-budget infeasibility as a condition-specific boundary, not as an algorithm failure or universal impossibility.

## Reproduction Suggestions

Maintain a candidate log with changed tasks, energy-LP status, objective values, SOC-endpoint audit and rejection reason. Compare a capacity-feasible initial solution with the accepted joint solution under the same constraints.
