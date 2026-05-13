# Math Modeling Workflow Instructions

This repository supports mathematical modeling training and competition work.

It has two connected purposes:

1. Build a reusable knowledge base from excellent mathematical modeling papers.
2. Support actual modeling competitions through problem analysis, model design, feasibility testing, visualization, paper writing, and final auditing.

Codex should follow the workflow below whenever working in this repository.

---

## 1. Core principles

1. Do not fabricate data, references, formulas, model results, experiments, figures, or citations.
2. Do not copy excellent papers verbatim.
3. Every model, dataset, reference, code result, figure, table, and conclusion must be traceable.
4. Code must be runnable.
5. Figures and tables must be reproducible.
6. Paper conclusions must be supported by formulas, data, code outputs, figures, tables, experiments, or cited references.
7. Excellent-paper experience is only a reference. It must not replace problem-specific domain analysis and mathematical reasoning.
8. Do not choose a model first and then force the problem to fit the model.
9. Do not mechanically combine attractive fragments from different papers unless their data interface, model interface, and conclusion interface are explicit.
10. Do not recreate legacy single-paper-note workflows or exclusive problem-type-folder workflows.

---

## 2. Repository structure

- `00_raw_papers/`: original excellent papers. Keep them unchanged.
- `02_knowledge_base/00_indices/`: index files and tag taxonomy.
- `02_knowledge_base/01_case_studies/`: full-problem case studies.
- `02_knowledge_base/02_knowledge_cards/`: reusable subproblem-level knowledge cards.
- `02_knowledge_base/03_pipeline_patterns/`: full-problem modeling pipeline patterns.
- `02_knowledge_base/04_views_by_task_type/`: non-exclusive task-type index views.
- `02_knowledge_base/05_domain_knowledge/`: domain-specific knowledge.
- `02_knowledge_base/06_general_presentation/`: general writing, visualization, formatting, and presentation patterns.
- `03_templates/`: reusable templates.
- `04_projects/`: practice projects and competition projects.
- `05_scripts/`: helper scripts.
- `06_outputs/figures/`: generated figures.
- `06_outputs/tables/`: generated tables.
- `06_outputs/papers/`: generated papers.
- `06_outputs/ai_usage/`: AI usage records.

---
---

## 2.1 External Skill routing

- Use `nature-figure` as a high-quality scientific figure reference. In mathematical modeling projects, it is only a supplement to `visualization-designer`; it must not sacrifice problem interpretability, Chinese mathematical modeling paper conventions, or reproducibility just to imitate Nature-style figures.
- Use `nature-polishing` to assist with English scientific expression and language polishing. In Chinese mathematical modeling papers, it is only a language-level reference; it must not replace `chinese-paper-writer` for structure, evidence checking, conclusion support, or final paper review.

---

## 3. Excellent-paper training workflow

When analyzing an excellent paper, follow this order:

1. Use `case-study-analyzer` to create a full-problem case study.
2. Use `knowledge-card-builder` to extract subproblem-level knowledge cards.
3. Extract or update pipeline patterns when the paper contains a reusable full-problem modeling chain.
4. Use `code-reproduction-orchestrator` when the paper provides appendix code, pseudocode, datasets, result files, or enough method detail to reproduce code and preserve reusable code patterns.
5. Update index files in `02_knowledge_base/00_indices/`.
6. Update task-type views in `02_knowledge_base/04_views_by_task_type/`.
7. Update general presentation knowledge only when the writing, visualization, or formatting pattern is genuinely reusable.

Do not skip the case study step.

Do not summarize an excellent paper only as one paper note.

---

## 4. Case study requirements

A case study must analyze the whole problem, not only individual models.

It must include:

1. Problem background and real-world essence.
2. Overall objective.
3. Subproblem decomposition.
4. Logical relation among subproblems.
5. Overall modeling pipeline.
6. Data flow and result flow.
7. Model interface analysis.
8. Paper narrative structure.
9. Full-problem strengths.
10. Full-problem risks and weaknesses.
11. Transferable experience.
12. Non-transferable parts.
13. Recommended knowledge cards.

Save case studies to:

`02_knowledge_base/01_case_studies/`

---

## 5. Knowledge card requirements

Each knowledge card must capture one reusable unit of experience.

A knowledge card must include:

1. Source paper.
2. Source case study.
3. Corresponding subproblem or paper section.
4. Knowledge type.
5. Task tags.
6. Model tags.
7. Data tags.
8. Domain tags.
9. Input.
10. Output.
11. Applicable conditions.
12. Unsuitable conditions.
13. Reusable parts.
14. Non-reusable parts.
15. Recommended previous or next modules.
16. Blind-imitation risk.
17. Reproduction suggestions.

Save knowledge cards to:

`02_knowledge_base/02_knowledge_cards/`

---

## 6. Actual competition workflow

When working on a new mathematical modeling competition problem, follow this order.

### Stage 1: Read and understand the problem

1. Identify the real-world background.
2. Identify the final deliverables required by the problem.
3. Identify all subproblems.
4. Identify available data, missing data, constraints, and assumptions.
5. Do not select models yet.

### Stage 2: Build the task graph

Use `task-graph-classifier`.

Output:

1. Subproblem task graph.
2. Task tags for each subproblem.
3. Dependencies among subproblems.
4. Required inputs and outputs for each subproblem.
5. Possible whole-problem modeling chains.

### Stage 3: Analyze domain knowledge

Use `domain-knowledge-analyst` when the problem depends on real-world mechanisms, domain constraints, or specialized background.

Output:

1. Domain background.
2. Meaning of variables.
3. Real-world constraints.
4. Mechanism relationships.
5. Modeling implications.

### Stage 4: Design full-problem modeling routes

Use `pipeline-pattern-matcher`.

Provide at least three routes:

1. Conservative and stable route.
2. Moderate innovation route.
3. High-risk high-reward route.

Each route must include:

1. Overall modeling pipeline.
2. Role of each subproblem.
3. Input and output of each model.
4. How each stage feeds the next stage.
5. Code implementation difficulty.
6. Paper presentation value.
7. Main failure risks.

### Stage 5: Design subproblem models

Use the appropriate modeling expert Skills.

Examples:

- Use `evaluation-modeling-expert` for evaluation, ranking, scoring, indicator systems, and scheme selection.
- Use `prediction-modeling-expert` for forecasting, regression, trend prediction, and risk prediction.
- Use `optimization-modeling-expert` for resource allocation, routing, scheduling, location selection, and constrained optimization.

For each subproblem model, specify:

1. Why this model is suitable.
2. Inputs.
3. Outputs.
4. Variables.
5. Assumptions.
6. Core formulas.
7. Algorithm.
8. Required data.
9. Risks and limitations.

### Stage 6: Check model interfaces

Use `model-interface-auditor`.

Check:

1. Whether each model has clear input and output.
2. Whether the output of one stage is used by the next stage.
3. Whether the models form a coherent chain.
4. Whether any model is decorative.
5. Whether conclusions from subproblems jointly support the final answer.

### Stage 7: Test feasibility

Use `model-feasibility-tester`.

Use `code-reproduction-orchestrator` together with `model-feasibility-tester` when feasibility testing requires reusable scripts, data-flow planning, run commands, intermediate outputs, or code-to-result traceability.

Before committing to a formal route, run or design minimal reproducible experiments.

Check:

1. Whether the model can run.
2. Whether data format is suitable.
3. Whether numerical problems appear.
4. Whether parameters are too sensitive.
5. Whether runtime is acceptable.
6. Whether results are interpretable.

### Stage 8: Choose the final route

Compare routes by:

1. Mathematical validity.
2. Domain fit.
3. Data availability.
4. Reproducibility.
5. Interpretability.
6. Visualization potential.
7. Paper-writing clarity.
8. Time risk.

Then choose:

1. Main route.
2. Backup route.
3. Abandoned routes and reasons.

### Stage 9: Produce formal results

Use `code-reproduction-orchestrator` as the code commander when turning the selected route into project code.

It should output:

- code architecture plan
- `run_all.py` or equivalent main entrypoint
- data/model/result flow table
- script responsibility table
- input-output contract table
- reproduction commands
- artifact manifest
- mapping from code outputs to paper figures, tables, and conclusions

For the selected route:

1. Implement reproducible code.
2. Save intermediate data when necessary.
3. Save figures to `06_outputs/figures/`.
4. Save tables to `06_outputs/tables/`.
5. Record key parameters.
6. Record random seeds.
7. Record data sources.

### Stage 10: Design figures and tables

Use `visualization-designer`.

Every figure or table must support a conclusion.

For each figure or table, specify:

1. Purpose.
2. Required data.
3. Supported conclusion.
4. Location in the paper.
5. Output path.
6. Reproducible code file.

### Stage 11: Write the paper

Use `chinese-paper-writer` when writing Chinese mathematical modeling papers.

The paper should include:

1. Problem restatement.
2. Problem analysis.
3. Assumptions.
4. Symbol description.
5. Model establishment.
6. Model solution.
7. Result analysis.
8. Sensitivity or robustness analysis.
9. Model evaluation and improvement.
10. References.
11. AI usage disclosure when required.

### Stage 12: Final audit

Use `model-validity-auditor`.

Use the reproducibility evidence, run commands, and artifact manifest from `code-reproduction-orchestrator` when checking code results.

Check:

1. Whether the model answers the original problem.
2. Whether assumptions are reasonable.
3. Whether variables and symbols are consistent.
4. Whether formulas are defined and justified.
5. Whether code results are reproducible.
6. Whether figures support conclusions.
7. Whether sensitivity or robustness analysis is adequate.
8. Whether there is blind imitation from excellent papers.
9. Whether the final conclusion is overstated.

---

## 7. Competition compliance rules

During a live competition:

1. Do not search, browse, summarize, cite, or reuse current-year problem discussions, answers, GitHub repositories, CSDN blogs, forum posts, social media posts, or chat group content.
2. You may use authoritative background materials, textbooks, official data, government or institutional reports, and general academic papers when allowed by the competition rules.
3. Any external source used must be recorded and cited.
4. Any AI-assisted modeling, coding, writing, translation, debugging, or review must be recorded when disclosure is required.
5. The team remains responsible for originality, correctness, and reproducibility.

---

## 8. Code requirements

1. Prefer Python with `numpy`, `scipy`, `pandas`, `matplotlib`, `scikit-learn`, and `statsmodels`.
2. Fix random seeds when randomness is used.
3. Save figures to `06_outputs/figures/`.
4. Save tables to `06_outputs/tables/`.
5. Save papers to `06_outputs/papers/`.
6. Save AI usage records to `06_outputs/ai_usage/`.
7. Do not overwrite raw data or raw papers.
8. Keep scripts reproducible.

If the task belongs to a project under `04_projects/<project_name>/`, outputs should be saved inside that project by default:

- `04_projects/<project_name>/06_figures/`
- `04_projects/<project_name>/07_tables/`
- `04_projects/<project_name>/08_paper/`
- `04_projects/<project_name>/09_audit/`
- `04_projects/<project_name>/10_ai_usage/`

Use root-level `06_outputs/` only for global outputs, template tests, cross-project summaries, or non-project tasks.

---

## 9. Writing requirements

1. The abstract must include problem, method, result, and conclusion.
2. Avoid unsupported claims such as “the result is good” or “the model is robust”.
3. Every conclusion must be traceable to data, formulas, experiments, figures, tables, or references.
4. Do not overstate model performance.
5. Explain limitations honestly.
6. Make subproblems connected through data flow, model flow, and conclusion flow.

---

## 10. Completion criteria

For each excellent paper, the completed output should include:

1. One case study.
2. Several knowledge cards.
3. Updated index files.
4. Updated task-type views.
5. Pipeline pattern updates when applicable.
6. Code reproduction notes and reusable code patterns when appendix code, datasets, or reproducible methods are available.
7. Clear notes on transferable and non-transferable parts.

For each new competition problem, the completed output should include:

1. Problem understanding summary.
2. Subproblem task graph.
3. Domain analysis when needed.
4. At least three candidate modeling routes.
5. Selected final modeling route.
6. Model interface audit.
7. Feasibility test results.
8. Code architecture, run commands, and artifact manifest from `code-reproduction-orchestrator`.
9. Figure and table plan.
10. Validity audit.
11. AI usage record when required.


## 11. Skill system evolution

All Skills in this repository are allowed to evolve through excellent-paper training and modeling-project review.

After each excellent paper or practice project, use `skill-evolution-manager` to decide whether new knowledge should update:

1. Knowledge Cards
2. Pipeline Patterns
3. Skill references
4. Skill templates
5. Skill checklists
6. Skill scripts
7. SKILL.md
8. A new Skill

Do not modify Skills automatically.

`SKILL.md` should remain short, stable, and focused on task scope, reasoning order, required output, and core rules.

Detailed reusable knowledge should be stored in `references/`.

Repeated output structures should be stored in `templates/`.

Repeated review criteria should be stored in `checklists/`.

Repeatable mechanical operations should be stored in `scripts/`.

Every Skill update must be recorded in:

`02_knowledge_base/00_indices/skill_update_log.md`

## 12.  Problem statement requirement for paper training

When analyzing an excellent paper, the official problem statement should be provided whenever available.

A complete training sample should include:

1. Official problem statement.
2. Excellent paper.
3. Attachments, datasets, or supplementary materials when available.
4. Any known competition metadata such as year, contest, problem ID, and award level.

When the official problem statement is available, the case study must compare the paper against the original problem requirements.

The analysis must check:

1. Whether the paper correctly understands the original problem.
2. Whether all required subproblems are addressed.
3. Whether the paper changes, simplifies, or ignores any requirement.
4. Whether the model pipeline serves the original problem rather than only the author's restatement.
5. Whether the final conclusions answer the original problem.

If the official problem statement is not available, clearly mark the analysis as based only on the paper's own restatement and reduce confidence in judgments about problem fit.

## Input completeness and evidence verification

Before generating a Case Study, record input completeness.

The analysis must check:

1. Whether the official problem statement exists and is readable.
2. Whether the excellent paper exists and can be text-extracted.
3. Whether attachments or datasets exist.
4. Whether official result templates such as xlsx, csv, or txt are required.
5. Whether the paper provides actual result files, code, or supplementary materials.
6. Whether paper tables can be verified against result files.
7. Whether the paper is text-based or scanned.

If any required input cannot be read or verified, clearly reduce the confidence level.

When a paper is scanned, the Case Study must state:

1. Reading method.
2. Verifiable page range.
3. Unverified content.
4. Reason for confidence reduction.

If the official problem requires xlsx, csv, txt, or other output artifacts, distinguish:

1. Official output template exists.
2. Paper result file exists.
3. Paper tables match the result file.
4. Unable to verify.

If result files cannot be verified, do not claim that the paper's submitted artifacts are consistent with the paper body.

## Git submission boundary rule

Before running git add ., inspect the working tree.

If there are changes not related to the current task, explicitly warn the user that git add . will include those changes.

Even if the user asks to run git add ., first list the risk when unrelated changes exist.

Recommended check:

1. Run git status --short.
2. Review modified, deleted, untracked, and renamed files.
3. If unrelated files exist, prefer adding explicit paths instead of git add ..
4. Only use git add . after the user confirms that all current changes should be included.

## Conservative skill evolution rule

New experience from the first source case should usually enter Knowledge Cards or Skill references first.

Do not update SKILL.md or create a new Skill only because one paper used a method.

Default policy:

1. First occurrence: prefer Knowledge Card or references update.
2. Repeated occurrence across multiple cases: consider updating selection rules or misuse warnings.
3. Stable repeated pattern: consider updating SKILL.md.
4. Major distinct workflow: consider new Skill candidate.

SKILL.md should change only when the core reasoning order, scope, required output, or major rule must change.

Every Skill update must be traceable to source cases, knowledge cards, and human approval.

