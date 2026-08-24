---
card_id: HuaShuCup2026_C_multiobjective_storage_anchor_degeneracy_guard
source_material: project:HuaShuCup2026_C_CalcPowerCoordination
source_case: 02_knowledge_base/01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md
evidence_source: 07_tables/q3_formal/q3_scheme_comparison.csv; 05_code/run_q3_storage_optimization.py; 09_audit/judge_feedback_workflow_training_audit_20260824.md
knowledge_type: validation_pattern
task_tags: multiobjective_optimization; energy_storage; baseline_comparison; feasibility; solver_evidence
model_tags: lexicographic_optimization; LP; payoff_matrix; normalization; anti_degeneracy
data_tags: SOC; charge_discharge; grid_purchase; renewable_output; export
domain_tags: energy_storage; data_center; power_system
recommended_views: optimization_view; validation_view; writing_view
pipeline_position: multiobjective_anchor_and_solution_audit
input_type: feasible energy model and several scalar objectives
output_type: reproducible anchors, balanced solution and valid comparison boundary
transferability: high
risk_of_blind_imitation: medium-high
---

# Multiobjective Storage Anchor Degeneracy Guard

## Core Reusable Experience

Single-objective LP anchors may have many equal-optimal trajectories. Do not interpret an arbitrary solver representative as causal evidence.

```text
min primary objective
-> hold primary within numerical tolerance
-> min unnecessary storage throughput
-> construct payoff matrix and normalized balanced solution
```

## Applicable And Unsuitable Conditions

- Applicable: continuous energy LP/MILP with several objectives and possible trajectory degeneracy.
- Unsuitable: cycling is explicitly valued, another tie-breaker is justified, or uniqueness is proven.

## Reusable Parts

1. Apply one tie-break rule to every anchor and balanced solution.
2. Name peak metrics exactly.
3. Mark a baseline with failed terminal SOC as a status reference, not a feasible competitor.
4. Recompute every criticized strategy's objective and hard constraints from original inputs.

## Solver-Evidence Distinction

| Solver | Required evidence |
|---|---|
| LNS/ALNS or stochastic heuristic | incumbent versus iteration/time, feasibility rate, stopping rule, multiple seeds, small-instance gap |
| MILP | status, incumbent, bound, MIP gap, runtime and node count |
| LP | status, feasibility residual, objective/tie-break sequence, runtime and degeneracy audit |

Judge feedback in this case flagged missing convergence comparison. The reusable lesson is to provide algorithm-appropriate evidence, not to fabricate an iterative curve for a direct LP solve.

## Blind-Imitation Risk

Identical anchor values do not prove universal objective alignment. Solver residuals also do not prove the business definition or comparator is correct.

## Reproduction Suggestions

Export primary optimum, tolerance, secondary objective, solver evidence, terminal SOC audit, energy-balance residual and peak definition for every strategy. Keep an unlocalized reviewer criticism unresolved until original-input recomputation identifies the issue.
