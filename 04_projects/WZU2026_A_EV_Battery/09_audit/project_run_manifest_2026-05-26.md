# WZU2026 A Project Run Manifest

- Created: 2026-05-26
- Project: `WZU2026_A_EV_Battery`
- Purpose: consolidate project code, output, and paper-evidence traceability for training deposition.
- Boundary: this manifest records existing project evidence. It does not rerun code and does not define a repository-wide `run_all.py` standard.

## 1. Script Responsibility Table

| Script | Responsibility | Primary outputs | Evidence status |
|---|---|---|---|
| `05_code/q1_clean_solver.py` | Q1 policy-compliance and capacity candidate solving | Q1 clean tables and figures | project evidence |
| `05_code/q2_clean_solver.py` | Q2 SUV scenario capacity interval and Pareto solving | Q2 clean tables and figures | project evidence |
| `05_code/q3_final_solver.py` | Q3 technology, sensitivity, and robustness analysis | Q3 final tables and figures | project evidence |
| `05_code/generate_final_visualizations.py` | final paper figure export | final `06_figures/` PNG/SVG files | project evidence |
| `05_code/export_final_paper.py` | final paper export | final paper Markdown and Word | project evidence |
| `05_code/export_abstract_versions.py` | abstract variant export | abstract examples | project evidence |
| `05_code/feasibility_check.py` | feasibility checks | feasibility report | project evidence |
| `05_code/coupling_lightweight_binary_solver.py` | coupling/lightweighting comparison | binary-coupling tables | project evidence |

## 2. Output Families

| Output family | Directory | Evidence use | Boundary |
|---|---|---|---|
| Q1/Q2/Q3 tables | `07_tables/` | capacity intervals, Pareto candidates, sensitivity, robustness, recommendations | scenario-dependent |
| final figures | `06_figures/` | paper visualization and result explanation | figures require claim map |
| paper outputs | `08_paper/` | final paper and abstract examples | wording is not a reusable style exemplar |
| audits | `09_audit/` | final validity, visualization, export, cleanup, source integrity | project review, not official excellent-paper evidence |
| references | `11_references/` | standard clauses and external source notes | source-specific |

## 3. Recommended Run-All Contract

The project currently has multiple focused scripts rather than one verified `run_all.py`. A future project-level run-all should record this order:

```text
source and constraint audit
-> Q1 clean solver
-> Q2 clean solver
-> Q3 final solver
-> final visualization generator
-> paper export
-> final validity and artifact audit
```

Minimum future command shape:

```text
python 04_projects/WZU2026_A_EV_Battery/05_code/run_all.py
```

If no `run_all.py` is created, an equivalent manifest must record exact commands and output paths.

## 4. Result-to-Paper Traceability

| Paper claim family | Supporting outputs | Required boundary |
|---|---|---|
| policy compliance | standard notes, formula version, Q1/Q2 compliance tables | vehicle classification and standard branch must be stated |
| capacity intervals | Q2 interval and Pareto tables | scenario parameters are assumptions |
| technology influence | Q3 sensitivity and technology-gain tables | technology packages are scenarios, not verified product data |
| robustness | Q3 robustness samples and summary | robustness is parameter perturbation, not empirical validation |
| recommendations | decision mapping, source notes, final audit | recommendations are conditional on model assumptions |

## 5. Missing Before Workflow Template Candidate

1. exact command list for every current script;
2. script-to-output manifest with timestamps or run IDs;
3. final paper reference check against retained artifacts;
4. sentence-level abstract claim-evidence table;
5. one explicit rejected figure/table or wording choice as a failure example.
