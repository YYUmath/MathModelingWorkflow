---
card_id: HuaShuCup2026_C_multiobjective_storage_anchor_degeneracy_guard
source_material: project:HuaShuCup2026_C_CalcPowerCoordination
source_case: 02_knowledge_base/01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md
evidence_source: 07_tables/q3_formal/q3_scheme_comparison.csv; 05_code/run_q3_storage_optimization.py; 09_audit/HuaShuCup2026_C_knowledge_deposition_evolution_review_20260811.md
knowledge_type: validation_pattern
task_tags: multiobjective_optimization; energy_storage; baseline_comparison; feasibility
model_tags: lexicographic_optimization; LP; payoff_matrix; normalization; anti_degeneracy
data_tags: SOC; charge_discharge; grid_purchase; renewable_output; export
domain_tags: energy_storage; data_center; power_system
recommended_views: optimization_view; validation_view; writing_view
pipeline_position: multiobjective_anchor_and_solution_audit
input_type: feasible energy model and several scalar objectives
output_type: reproducible anchor set, balanced solution and valid comparison boundary
transferability: high
risk_of_blind_imitation: medium-high
---

# Multiobjective Storage Anchor Degeneracy Guard

## Core Reusable Experience

Single-objective LP anchors can have many equal-optimal energy trajectories. Do not interpret an arbitrary solver representative as causal evidence. For each anchor, first optimize the primary metric, then hold it within a numerical tolerance and minimize an implementation-neutral secondary quantity such as total charging/discharging throughput.

```text
min primary objective
-> impose primary <= optimum + tolerance
-> min unnecessary storage throughput
-> construct payoff matrix and normalized balanced solution
```

## Applicable Conditions

- Continuous energy LP/MILP with cost, carbon, peak or variability objectives.
- Multiple optima can produce visibly different charge/discharge curves.
- A payoff matrix is used to choose a compromise policy.

## Unsuitable Conditions

- The problem explicitly values cycling or has a different justified tie-breaker.
- Anchors are unique by model proof or a material discrete policy rule.

## Reusable Parts

1. Apply the same tie-break rule to every anchor and the balanced solution.
2. Name the peak metric exactly; e.g., “sum of regional positive net-purchase peaks” is not a system synchronous peak.
3. Mark a baseline with failed terminal SOC as a status reference, not a feasible competing scheme.

## Reproduction Suggestions

Export primary optimum, tolerance, secondary objective, SOC endpoint audit, energy-balance residual and peak definition for every anchor. In the paper, explain identical anchors as an observed objective alignment under current constraints, not proof that the objectives are always equivalent.
