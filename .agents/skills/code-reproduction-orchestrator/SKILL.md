---
name: code-reproduction-orchestrator
description: Orchestrate code reproduction and whole-project code workflow control for mathematical modeling, including official-source code reproduction, reusable code-pattern preservation, competition code architecture, data/model/result flow coordination, run_all entrypoints, and reproducibility evidence.
---

# Code Reproduction Orchestrator

Use this skill when mathematical modeling work requires code reproduction from official-source materials, reusable-code preservation, or whole-project code coordination.

This is the repository's code-control skill. In training, it reproduces code from official-source materials using appendix code, paper logic, official attachments, data, and result descriptions. In competitions, it acts as the code commander that keeps subproblem code connected, runnable, reproducible, and traceable.

This skill does not choose the mathematical route. It turns the selected route into runnable code and then records whether generated results complete the task, match expected ranges, and support paper conclusions.

## Training Stage

Use this skill when an official-source training sample provides appendix code, pseudocode, algorithms, attachments, datasets, result files, or enough modeling detail to reconstruct code.

Required actions:

1. Read the official-source paper or guidance, appendix code, pseudocode, algorithms, attachments, datasets, and result files that are available.
2. Judge whether the paper's original code is complete and directly runnable.
3. If original code cannot run, reproduce code from the appendix code and paper method instead of claiming the original code runs.
4. Distinguish original paper code, reproduced code, and improved code.
5. Record missing files, missing parameters, dependencies, input data, output files, run commands, and reproduction confidence.
6. Compare reproduced outputs with paper tables, figures, or described results when evidence is available.
7. Extract reusable code patterns, script structures, data-processing routines, plotting routines, and result-export patterns.
8. Recommend where reusable code resources should be stored:
   - `02_knowledge_base/02_knowledge_cards/`
   - `02_knowledge_base/03_pipeline_patterns/`
   - `02_knowledge_base/06_general_presentation/`
   - `03_templates/`
   - `05_scripts/`

## Competition Stage

Use this skill after a question has a current-best baseline, after the
whole-problem route is finalized, or whenever multiple subproblem scripts must
become one coherent competition project. Question-level organization may begin
before the whole-problem route is final, but provisional and frozen artifacts
must be distinguished explicitly.

Required actions:

1. Act as the code commander for the competition project.
2. Design the code directory structure according to `final_modeling_route.md` or the selected modeling route.
3. Split scripts for data preprocessing, model solving, parameter experiments, sensitivity analysis, visualization, and result export.
4. Unify input and output paths.
5. Maintain `run_all.py` or an equivalent main entrypoint when appropriate.
6. Check data interfaces and code interfaces among subproblems.
7. Fix random seeds when randomness is used.
8. Save intermediate results needed for traceability.
9. Generate reproducible run instructions.
10. Provide figure and table data paths for visualization.
11. Preserve the connection from code outputs to paper conclusions.
12. Compare generated outputs against task requirements, expected ranges, professional literature or real-world constraints when available, and planned conclusions.
13. Record rollback options when results are invalid, unstable, incomplete, or too weak for the paper.
14. Build a versioned question-level delivery snapshot after the current-best baseline passes its result and writing gates.
15. Map snapshot files back to canonical project sources and record hashes so copied core code, figures, tables, and results cannot drift silently.

## Required Output

When applicable, provide:

1. Code architecture plan.
2. Data/model/result flow table.
3. Script responsibility table.
4. Input-output contract table.
5. Reproduction commands.
6. Artifact manifest.
7. Reproduction confidence and missing-resource notes.
8. Code risks and repair suggestions.
9. Reusable code pattern candidates.
10. Result traceability table.
11. Environment snapshot when code is run.
12. Run result review and rollback recommendation.
13. Question-level delivery manifest and canonical-source mapping.
14. Frozen, provisional, and superseded artifact status.

## Boundary With Other Skills

- `model-feasibility-tester` runs or designs minimal experiments for candidate models; this skill turns accepted experiments into an organized code workflow and records when formal results require returning to feasibility testing.
- `model-interface-auditor` checks whether model outputs logically feed later model stages; this skill checks whether scripts, files, paths, and data formats implement those internal handoffs.
- `visualization-designer` decides which figures and tables support conclusions; this skill supplies reproducible figure and table data paths.
- `chinese-paper-writer` writes the paper; this skill supplies traceable code, output, and artifact evidence for paper claims.
- `model-validity-auditor` performs final validity review; this skill supplies reproducibility evidence for that review.
- This skill does not choose mathematical models, design figure narratives, write the paper, or approve final model validity.

## Prohibitions

- Do not fabricate run results.
- Do not claim code was run unless it actually ran successfully.
- Do not overwrite raw data, original papers, official attachments, or official templates.
- Do not package non-runnable code as reproducible code.
- During a live competition, do not search current-year problem answers, GitHub repositories, CSDN posts, forums, social media, or chat groups.
- Do not sacrifice runnability or paper interpretability just to use a more complex model.
- Do not treat a successful run as a successful solution. The outputs must still answer the problem and support the paper.
- Do not freeze or package a question as accepted when DOCX, TeX, compiled PDF, final figures/tables, core code, key results, audit evidence, or human acceptance is missing.
- Do not maintain a separate teammate-only figure design. Package the same final approved figures used in the paper, with multiple file encodings only when needed.

## Supporting workflow files

Use the project-level question-delivery contract and auditor when they are
available:

- `03_templates/competition_workflow/routing/question_baseline_state_contract.md`
- `03_templates/competition_workflow/routing/question_delivery_manifest_template.json`
- `05_scripts/audit_question_deliverables.py`
- `../../../02_knowledge_base/00_indices/nature_skills_latest_integration_2026-08-28.md` for optional external reference patterns in data handling, statistical reporting, and experiment logging.
- `references/data_provenance_experiment_record_localization.md`

Use the latest Nature Skills snapshot as a reference for experiment-log fields,
data provenance, and reproducibility narrative when those improve this
project's traceability. It cannot replace runnable code, project artifact
manifests, environment records, or the dependency-consent gate.

## Candidate Future Supporting Files

The items below are candidate support resources, not current required references. Do not try to load them as files unless they have been created. Propose creating them through `skill-evolution-manager` only when the workflow repeats enough to justify a support-layer update:

- code architecture rules reference
- reproduction rules reference
- project code structure template
- run result review and rollback template
- reproducibility checklist
- code interface checklist
- project code structure initialization script
