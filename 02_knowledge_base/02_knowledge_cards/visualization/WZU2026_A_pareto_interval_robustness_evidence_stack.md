---
card_id: WZU2026_A_pareto_interval_robustness_evidence_stack
source_case: 04_projects/WZU2026_A_EV_Battery/09_audit/final_submission_experience_distillation_2026-05-16.md
source_paper: project:WZU2026_A_EV_Battery_final_submission
evidence_source: 04_projects/WZU2026_A_EV_Battery/09_audit/final_submitted_paper_text_extract_2026-05-16.txt; 04_projects/WZU2026_A_EV_Battery/09_audit/optimized_code_run_report.md; 04_projects/WZU2026_A_EV_Battery/07_tables/q3_final_robustness_summary.csv
knowledge_type: visualization_pattern
task_tags: result_presentation; pareto_analysis; capacity_interval; robustness_analysis
model_tags: pareto_filtering; interval_solution; monte_carlo; sensitivity_analysis
data_tags: figure_stack; summary_table; robustness_summary
domain_tags: engineering_decision; general_competition_project
recommended_views: visualization_view; optimization_view; validation_view
pipeline_position: result_analysis_and_paper_evidence
input_type: pareto_table; capacity_interval; sensitivity_table; robustness_summary
output_type: evidence_stack; figure_table_plan
transferability: medium-high
risk_of_blind_imitation: medium
---

# Knowledge Card: Pareto-Interval-Robustness Evidence Stack

## 1. Core reusable experience

When a problem has uncertain parameters and conflicting objectives, use a layered evidence stack instead of a single result table:

```text
capacity or decision interval
-> Pareto trade-off figure/table
-> sensitivity analysis
-> robustness summary
-> bounded conclusion
```

## 2. Applicable conditions

- Multiple objectives conflict.
- The problem lacks complete real-world parameter calibration.
- The paper must justify a representative solution without claiming universal optimality.

## 3. Unsuitable conditions

- Problems with one clear deterministic optimum and complete data.
- Problems where Pareto filtering is decorative and not used in conclusions.

## 4. Input

- Feasible interval table.
- Pareto candidate table.
- Sensitivity analysis table.
- Robustness sampling summary.

## 5. Output

- Figure/table stack that supports result analysis.
- Bounded conclusion language.
- Evidence map from figures/tables to paper claims.

## 6. Reusable parts

- Present intervals before representative optima.
- Use Pareto plots to explain trade-offs.
- Use sensitivity to identify important parameters.
- Use robustness to limit overclaiming.

## 7. Non-reusable parts

- Specific battery capacity values.
- Specific technology-package names.

## 8. Blind-imitation risk

Medium. Pareto and robustness figures can look persuasive even when parameters are arbitrary. Always connect them to decision claims.

## 9. Reproduction suggestions

Before final writing, prepare a claim-evidence table:

| Claim | Supporting interval/table/figure | Boundary |
|---|---|---|
