---
card_id: CUMCM_2022_A_heuristic_search_without_theory_warning
source_case: CUMCM_2022_A_case_study
source_paper: A001 official excellent paper; official guidance
evidence_source: CUMCM_2022_A_official_guidance_note; A001 OCR pages 10-13 and 18-20
knowledge_type: pitfall
task_tags: [optimization_modeling, mechanism_modeling]
model_tags: [genetic_algorithm, analytical_solution, average_power]
data_tags: [parameter_range]
domain_tags: [wave_energy]
recommended_views: [optimization_modeling, model_validity]
pipeline_position: optimizer_selection
input_type: optimization objective and parameter ranges
output_type: model-selection warning
transferability: high
risk_of_blind_imitation: medium-high
---

# Heuristic Search Without Theory Warning

## 1. Source Position

- Source paper: A001 official excellent paper.
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_A_case_study.md`.
- Evidence source: official guidance and A001 OCR.
- Corresponding subproblem: Q2 and Q4.
- Pipeline position: optimizer selection after objective definition.

## 2. Core Reusable Experience

When a problem has a low-dimensional parameter range and a physically derived objective, do not jump directly to a genetic algorithm. First check whether analytical, semi-analytical, grid, one-dimensional search, or deterministic optimization routes are more transparent.

## 3. Applicable Conditions

- Objective is explicitly derived.
- Parameter dimension is small.
- Official guidance or model structure suggests theoretical analysis.

## 4. Unsuitable Conditions

- High-dimensional nonconvex problems where deterministic routes are infeasible.
- Black-box simulation objectives with severe discontinuities.

## 5. Input

- Parameter ranges.
- Objective formula.
- Solver cost.
- Official guidance or theoretical structure.

## 6. Output

- Optimizer selection rationale.
- Warning against decorative heuristic algorithms.

## 7. Method or Model Framework

```text
derive objective
-> check dimension and smoothness
-> try theoretical or deterministic route
-> use heuristic search only with justification and validation
```

## 8. Strengths

This improves interpretability and avoids fashionable model stacking.

## 9. Reusable Parts

- Optimizer selection gate.
- Theory-before-heuristic reasoning.
- Requirement to validate heuristic search results.

## 10. Non-Reusable Parts

- The conclusion that GA is wrong for every damping problem.
- A001's exact GA parameters.

## 11. Transferability

High. This is a broad optimization modeling caution.

## 12. Risk of Blind Imitation

Medium-high. Excellent papers may use GA successfully, but copying GA without checking the objective structure is risky.

## 13. Recommended Views

- optimization modeling
- model validity audit
- modeling idea analysis

## 14. Suitable Previous and Next Modules

### Previous Modules

- mechanism model
- objective derivation

### Next Modules

- feasibility test
- sensitivity analysis
- final validity audit

## 15. Reproduction Suggestions

Compare a heuristic result against a coarse grid or deterministic baseline before presenting it as optimal.

## 16. Risks

- Mathematical risk: global optimality is overstated.
- Data risk: objective is sensitive to solver step size.
- Evidence risk: excellent-paper values are unreproduced.
- Writing risk: "genetic algorithm" becomes decoration rather than method.
