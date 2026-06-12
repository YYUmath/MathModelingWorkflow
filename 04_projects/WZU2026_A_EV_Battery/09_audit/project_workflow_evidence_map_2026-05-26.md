# WZU2026 A Project Workflow Evidence Map

- Created: 2026-05-26
- Project: `WZU2026_A_EV_Battery`
- Purpose: reverse-distill project-level workflow evidence into training-deposition form.
- Boundary: this is a project-review training artifact, not a Skill update and not an official excellent-paper analysis.

## 1. Workflow Chain

```text
problem constraints and source notes
-> optimized route and formula version
-> clean solvers and final solver scripts
-> generated tables and figures
-> validity, visualization, and paper-export audits
-> final paper and abstract distillation
-> reusable project lessons
```

## 2. Run and Artifact Evidence

| Stage | Evidence files | Current role | Gap before template proposal |
|---|---|---|---|
| source and constraints | `03_notes/problem_constraints.md`; `03_notes/source_index.md`; `11_references/source_notes.md` | source traceability and domain boundary | consolidate source confidence table |
| model route | `03_notes/final_optimized_route.md`; `04_models/optimized_model_formula_version.md` | final route and formulas | map every formula to code variable and result table |
| code execution | `05_code/q1_clean_solver.py`; `05_code/q2_clean_solver.py`; `05_code/q3_final_solver.py`; `05_code/generate_final_visualizations.py` | runnable project scripts | one project-level run command or manifest |
| output tables | `07_tables/` | model outputs and result evidence | output manifest with producing script and paper claim |
| figures | `06_figures/` | paper evidence and explanation | figure/table claim-evidence map |
| final audit | `09_audit/final_optimized_validity_audit.md`; `09_audit/final_visualization_report.md`; `09_audit/final_paper_export_report.md` | audit closure | failure-and-fix table |
| paper | `08_paper/final_paper_ev_battery_capacity.md`; `08_paper/abstract_after_fullpaper_refined_example.md` | final narrative | sentence-level claim-evidence map for abstract |

## 3. Claim-Evidence Map Seed

| Paper claim type | Required evidence | Existing evidence | Boundary |
|---|---|---|---|
| policy compliance | standard clause, formula, code output, compliance margin table | `GB36980_key_clauses.md`; final validity audit | ordinary vehicle classification is a scenario boundary |
| capacity interval | scenario parameters, feasible interval table, Pareto comparison | Q2 tables and Pareto figures | intervals are scenario-dependent |
| technology influence | sensitivity and robustness outputs | Q3 tables, robustness summary, sensitivity figures | technology packages are scenarios, not verified product data |
| policy/enterprise recommendation | model output plus source notes | final route, source notes, final paper | recommendations must remain conditional |

## 4. Failure and Repair Lessons

| Failure risk | Repair already used | Reusable training value |
|---|---|---|
| scenario parameter written as fact | final validity audit forces boundary language | useful for final audit checklist evidence |
| Pareto result written as universal optimum | route uses intervals and representative choices | useful for visualization and writing cards |
| figure not tied to conclusion | final visualization report lists generated figures | needs stronger claim-evidence map |
| project artifact sprawl | cleanup manifest records retained artifacts | useful for code-reproduction artifact control |

## 5. Promotion Boundary

This project can support a `workflow_template_candidate` only after:

1. one project-level run command or manifest is written;
2. output tables and figures are mapped to paper claims;
3. final abstract sentences are mapped to evidence;
4. the artifact cleanup manifest is checked against the final paper references.

It should not be used alone to update `SKILL.md`.
