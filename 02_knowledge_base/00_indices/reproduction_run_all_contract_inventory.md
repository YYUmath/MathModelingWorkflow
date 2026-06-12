# Reproduction and Run-All Contract Inventory

- Created: 2026-05-26
- Purpose: record runnable evidence and missing run contracts before any Skill script/template proposal.
- Boundary: this file does not create or approve a `run_all.py` standard. It records evidence gaps.

## 1. Current Runnable Evidence

| Source | Command or script | Current evidence | Current level | Main gap |
|---|---|---|---|---|
| CUMCM 2022 A | `python 05_scripts/reproduce_cumcm_2022_a_wave_synthetic.py` | synthetic heave-only ODE-to-power demo; report and figure recorded in maturity review | `validated_reference` | not A001 exact formula, official workbook, or submitted numerical reproduction |
| CUMCM 2022 B | `python 05_scripts/reproduce_cumcm_2022_b_bearing_synthetic.py` | synthetic bearing-only localization demo | `validated_reference` | not B030 exact results; identity ambiguity still needs checklist evidence |
| CUMCM 2022 C | `python 05_scripts/reproduce_cumcm_2022_c_minimal.py` | minimal baseline from official attachment; row-sum and classification chain evidence | `validated_reference` | needs reusable preprocessing/validation checklist and artifact manifest consolidation |
| CUMCM 2024 C | `python 05_scripts/reproduce_cumcm_2024_c_lp_template_audit.py` | one-year LP/template-audit skeleton | `validated_reference` | lacks 2024-2030, bean rotation, Q2 uncertainty, Q3 correlation/substitution, complete workbook export |
| WZU2026 A EV Battery | project scripts under `04_projects/WZU2026_A_EV_Battery/05_code/` | Q1/Q2/Q3 solvers, visualization generator, export scripts, final audits | project evidence | lacks one consolidated run-all contract and cross-artifact manifest |

## 2. Minimum Run Contract

Every future reproduction or project-run sample should record:

| Contract field | Required content |
|---|---|
| command | exact command from repository root |
| input files | raw data, official attachments, manually curated parameters, and generated intermediate files |
| output files | tables, figures, papers, audit reports, logs, and templates |
| parameter status | fixed by official source, estimated, scenario, random, or manually chosen |
| random seed | seed value or statement that no randomness is used |
| artifact manifest | each output path, producing script, and downstream paper use |
| result-to-paper mapping | conclusion, table/figure, and code output |
| failure modes | numerical instability, missing template, OCR uncertainty, infeasible constraints, overclaim risk |

## 3. First Completion Targets

| Target | Required additions | Promotion after completion |
|---|---|---|
| CUMCM 2022 C | add consolidated data audit, preprocessing contract, unknown prediction table, sensitivity table, artifact manifest | candidate for `reusable_template_ready`, not stable |
| CUMCM 2024 C | extend one-year LP to multi-year rotation and official templates; add uncertainty/correlation runs | candidate for `reusable_template_ready`, not stable |
| CUMCM 2023 B | build route-coordinate and overlap/leakage audit reproduction | `validated_reference` can become template candidate |
| CUMCM 2024 B | build sampled-parameter to expected-profit rerun engine with parameter-status table | `validated_reference` can become template candidate |
| WZU2026 A | add project-level run contract tying final code, figures, tables, paper, and audit reports | `workflow_template_candidate` |

## 3.1 Contract Files

| Target | Contract file | Function |
|---|---|---|
| CUMCM 2022 C | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_C_reproduction_completion_contract.md` | defines workbook audit, compositional preprocessing, classification, unknown prediction, sensitivity, and manifest gates |
| CUMCM 2023 B | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2023_B_route_audit_completion_contract.md` | defines coordinate, formula sanity, route, overlap/leakage, and template gates |
| CUMCM 2024 B | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_B_uncertainty_decision_completion_contract.md` | defines parameter status, strategy table, quality-state, uncertainty rerun, and decision-change gates |
| CUMCM 2024 C | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_C_multiyear_template_completion_contract.md` | defines multi-year rotation, bean-rotation, uncertainty, correlation, and template export gates |
| WZU2026 A | `04_projects/WZU2026_A_EV_Battery/09_audit/project_workflow_evidence_map_2026-05-26.md` | maps project source, route, code, outputs, figures, audits, and paper claims |

## 3.2 Closure Reports Added

| Target | Closure file | Evidence result |
|---|---|---|
| CUMCM 2022 C | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_C_reproduction_closure_report_2026-05-26.md` | existing baseline artifacts close workbook audit, classifier, unknown prediction, and manifest gates |
| CUMCM 2024 C | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_C_single_year_template_closure_report_2026-05-26.md` | existing one-year skeleton closes workbook-to-LP-to-template interface only |
| WZU2026 A | `04_projects/WZU2026_A_EV_Battery/09_audit/project_run_manifest_2026-05-26.md` | existing project scripts and outputs are consolidated into a run-manifest seed |

## 4. Do-Not-Promote Conditions

Do not promote a reproduction sample if:

1. it uses OCR appendix code without reconstruction and execution;
2. it reproduces a toy interface but not the official artifact required by the problem;
3. it lacks an input-output contract;
4. it lacks paper-claim mapping;
5. it hides scenario parameters as factual data;
6. it rewrites old outputs without recording producing command and parameter state.
