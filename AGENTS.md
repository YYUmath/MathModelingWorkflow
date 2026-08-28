# Math Modeling Workflow Instructions

This repository supports mathematical modeling training and competition work.

It has two connected purposes:

1. Build a reusable knowledge base from official mathematical modeling sources, including official excellent papers, official problem statements, attachments, result templates, and official post-contest guidance.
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
7. Official source experience is only a reference. It must not replace problem-specific domain analysis and mathematical reasoning.
8. Do not choose a model first and then force the problem to fit the model.
9. Do not mechanically combine attractive fragments from different papers unless their data interface, model interface, and conclusion interface are explicit.
10. Do not let interface or reproducibility checks replace modeling thought. They are internal quality gates; route design must still explain model choice, horizontal advantage, question-chain fit, and innovation value.
11. Do not recreate legacy single-paper-note workflows or exclusive problem-type-folder workflows.

---

## 2. Repository structure

- `.agents/skills/`: project-level Skills. Keep `SKILL.md` concise; store detailed reusable knowledge in each Skill's `references/`, `templates/`, `checklists/`, or `scripts/`.
- `00_raw_papers/`: optional cache and source notes for official materials fetched on demand. Do not treat removed or obsolete local corpora as active training data.
- `02_knowledge_base/00_indices/`: index files and tag taxonomy.
- `02_knowledge_base/01_case_studies/`: full-problem case studies.
- `02_knowledge_base/02_knowledge_cards/`: reusable subproblem-level knowledge cards.
- `02_knowledge_base/03_pipeline_patterns/`: full-problem modeling pipeline patterns.
- `02_knowledge_base/04_views_by_task_type/`: non-exclusive task-type index views.
- `02_knowledge_base/05_domain_knowledge/`: domain-specific knowledge.
- `02_knowledge_base/06_general_presentation/`: general writing, visualization, formatting, and presentation patterns.
- `02_knowledge_base/07_official_guidance/`: official post-contest guidance, official solution notes, judging commentary, and source-verified training notes.
- `03_templates/`: reusable templates.
- `04_projects/`: practice projects and competition projects.
- `05_scripts/`: helper scripts.
- `06_outputs/figures/`: generated figures.
- `06_outputs/tables/`: generated tables.
- `06_outputs/papers/`: generated papers.
- `06_outputs/ai_usage/`: AI usage records.
- `99_external/`: external source snapshots, imported Skill sources, and third-party references. Do not treat external sources as active project Skills until they pass integration audit.

---
---

## 2.1 External Skill routing

- Use `nature-figure` as a high-quality scientific figure foundation for evidence logic, layout discipline, export standards, and visual QA. In mathematical modeling projects, `visualization-designer` remains the task entry and final gate: figures must support conclusions, follow Chinese mathematical modeling paper conventions, use project output paths, and stay reproducible.
- Use `nature-polishing` as a high-quality scientific writing foundation for argument structure, paragraph logic, reader workflow, hedging, and academic expression. In Chinese mathematical modeling papers, `chinese-paper-writer` remains the task entry and final gate: text must follow competition structure, preserve model-result-conclusion traceability, and avoid unsupported claims.
- Use `research-paper-writing` as an English research-paper writing and reviewer-facing structure reference, especially for Abstract, Introduction, Method, Experiments, claim-evidence mapping, and pre-submission self-review. In Chinese mathematical modeling papers, it is only a supplementary reference; it must not replace `chinese-paper-writer`, `model-validity-auditor`, or project-specific evidence traceability rules.
- For competition-style writing training, route high-quality language and figure ideas through a competition-style filter: clear problem fit, traceable claims, concise Chinese mathematical modeling expression, reproducible figures/tables, and no unsupported novelty or performance claims.
- Use `modeling-idea-analyzer` after task graph and domain analysis, before `pipeline-pattern-matcher`, to generate and compare modeling ideas. It can learn schema-retrieval, verification-gate, and multi-agent-handoff ideas from public research-agent projects, but official competition materials remain the strongest training evidence.
- Use `external-skill-integrator` before absorbing external, plugin, GitHub, public-repo, or third-party Skills into this repository. External Skills are not demoted by default; first judge whether their core capability can become a stable project capability, then decide whether to adopt, adopt with guardrails, merge, convert to support files, keep external, or reject.
- Use the GitHub collaboration layer for repository engineering work: `github-collaboration-orchestrator` for GitHub triage and routing, `github-pr-review-handler` for PR review feedback, `github-ci-debugger` for GitHub Actions or CI failures, and `git-publish-orchestrator` for branch/stage/commit/push/PR publication. These Skills must not replace mathematical modeling reasoning, source verification, reproducibility evidence, or final model validity audit.

---

## 3. Official-source training workflow

Training sources may include official excellent papers, official problem statements, attachments, result templates, official post-contest explanations, official solution notes, and official judging or teaching guidance.

Before analysis, verify the source:

1. Prefer official competition websites, official organizer releases, official university/committee publication pages, or official post-contest materials.
2. Record source URL, access date, source organization, source type, year, contest, problem ID, and whether the material is an excellent paper, problem statement, attachment, result template, or official guidance.
3. Do not treat forum posts, CSDN/blog posts, GitHub repositories, social media, commercial course notes, or reposted files as official guidance.
4. If an excellent paper and official post-contest guidance disagree, preserve the conflict instead of forcing them into one conclusion.
5. Distinguish author choices in an excellent paper from official guidance and from reusable skill knowledge.
6. For language-quality learning, assign passage-level source roles. Official
   excellent-paper status does not make every passage a positive language
   benchmark. Project and practice papers may support negative cases or
   evidence-chain learning, but must not count as positive excellent-paper
   language evidence by default.

When analyzing an official excellent paper, follow this order:

1. Use `case-study-analyzer` to create a full-problem case study.
2. Use `knowledge-card-builder` to extract subproblem-level knowledge cards.
3. Extract or update pipeline patterns when the paper contains a reusable full-problem modeling chain.
4. Use `code-reproduction-orchestrator` when the paper provides appendix code, pseudocode, datasets, result files, or enough method detail to reproduce code and preserve reusable code patterns.
5. Compare the paper against any available official post-contest guidance and record alignment, divergence, and lessons that should not be copied blindly.
6. Extract competition-style presentation knowledge when the abstract, figure/table design, paper structure, or explanation strategy is genuinely reusable.
7. When writing quality is a training target, perform excellent-paper writing
   anatomy at paper, section, paragraph, sentence-group, and evidence-placement
   levels. Extract rhetorical decisions and structure, not source-paper
   wording. Before counting a passage as positive language evidence, verify the
   official source and page image, screen the passage for language quality, and
   record unsuitable conditions and weak neighboring expressions.
8. Update index files in `02_knowledge_base/00_indices/`.
9. Update task-type views in `02_knowledge_base/04_views_by_task_type/`.
10. Update general presentation knowledge only when the writing, visualization, or formatting pattern is genuinely reusable.

When analyzing official post-contest guidance without a specific excellent paper:

1. Save the source-verified guidance note to `02_knowledge_base/07_official_guidance/`.
2. Extract only transferable requirements, recommended modeling mindsets, common mistakes, scoring preferences, and presentation expectations.
3. Do not invent missing model details or numerical results.
4. Use `skill-evolution-manager` to decide whether guidance should update Knowledge Cards, Skill references, templates, or checklists.

Do not skip the case study step.

Do not summarize an excellent paper or official guidance only as one paper note.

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

### Stage gate rule

Each stage must produce a concrete checkpoint output. Do not automatically enter the next stage until the current stage is complete enough for the user or team to accept it. If the stage output is weak, incomplete, or strategically wrong, revise the current stage before moving on.

Typical checkpoint decisions:

1. Accepted: continue to the next stage.
2. Revise: stay in the current stage and improve it.
3. Branch: keep multiple options for the next stage.
4. Stop: wait for missing data, user choice, or external verification.

### Route hypothesis and question-baseline rule

The early full-problem route is a concise route hypothesis, not a premature
commitment to the final model or algorithm. It should identify the modeling
essence, the role of each question, plausible model families, expected
question-to-question support, major risks, and the tests that will decide the
details. Keep it short enough that it can be revised without protecting sunk
work.

Detailed model selection is performed question by question. For each question,
use the following state progression:

```text
route hypothesis
-> question candidates
-> detailed model and algorithm design
-> reproducible comparison and validity checks
-> current-best question baseline
-> paper, figure, table, code, and audit package
-> human acceptance
-> frozen baseline for the next question
```

Use these status labels when useful:

```text
draft -> candidate -> feasibility_passed -> current_best
-> paper_ready -> human_accepted -> frozen_baseline -> superseded
```

`current_best` means the best supported option among the candidates actually
tested under the available data, evidence, time, and computing constraints. It
does not mean that global mathematical optimality or automatic best-route
selection has been proved.

Do not enter the next question until the current question has a human-accepted
delivery package. If a later question exposes a real defect in an upstream
baseline, reopen it explicitly, create a new version, record the downstream
impact, and preserve the superseded version instead of silently overwriting it.

### Stage 1: Read and understand the problem

Use `problem-understanding-researcher`.

1. Identify the real-world background.
2. Identify the final deliverables required by the problem.
3. Identify all subproblems.
4. Identify available data, missing data, constraints, and assumptions.
5. Search authoritative professional literature, standards, reports, institutional data, or background materials when allowed by the competition rules and useful for understanding the problem.
6. For each question, identify its target, preliminary modeling direction, required input, required output, hidden constraints, and success criterion.
7. Examples of preliminary directions include evaluation, prediction, optimization, mechanism analysis, simulation, graph/network, classification, data processing, visualization, and writing.
8. Do not select models yet. The direction label is a starting hypothesis, not a final model choice.

During a live competition, do not search current-year problem discussions, answers, GitHub repositories, CSDN/blog solution notes, forums, social media, or chat-group content. Use background search only for legitimate domain understanding, data interpretation, standards, and general professional context.

Stage 1 checkpoint: the team should be satisfied that every question's target, direction, input, output, hidden constraints, and success criterion are clear before entering Stage 2.

### Stage 2: Build the task graph

Use `task-graph-classifier`.

Output a concise idea comparison rather than a near-final model design:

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

### Stage 3.5: Set professional-domain modeling baseline

Use `professional-domain-modeling-expert` when professional background, literature, standards, industry constraints, physical mechanisms, chemical mechanisms, policy rules, engineering constraints, or specialized data meaning materially affects model choice.

Output:

1. Professional interpretation of each question.
2. Key domain variables, units, mechanisms, constraints, thresholds, scenarios, or empirical relations.
3. Formula sketches or mechanism relations before generic model selection.
4. Recommended professional-domain modeling direction for each question.
5. Formula-stacking risks and models that would be professionally misleading.
6. Evidence or source gaps that must be verified before route commitment.

Stage 3.5 checkpoint: the team should be satisfied that the model direction is grounded in the professional background rather than only in generic mathematical templates before entering Stage 4.

### Stage 4: Analyze modeling ideas

Use `modeling-idea-analyzer`.

Output:

1. Modeling essence of the whole problem.
2. Candidate modeling schemas or model families for each subproblem or stage, using the professional-domain modeling baseline when available.
3. Conservative, moderate innovation, and high-risk high-reward idea routes.
4. Data demand, assumptions, implementation difficulty, interpretability, paper presentation value, and risks for each route.
5. Model choice rationale, horizontal comparison against plausible alternatives, question-chain fit, and innovation value for each route.
6. Models or routes that should not be used.
7. Minimum feasibility test that will decide each unresolved tactical choice.
8. Provisional main direction and backup direction, with decisions explicitly deferred to question-level testing.

The conservative route is not the automatic winner. Use it as a baseline, then judge whether a moderate innovation or high-risk high-reward route improves problem fit, robustness, decision value, or paper presentation enough to justify the added risk.

Do not derive every formula, lock every algorithm, choose solver parameters, or
write final-model language at this stage. Include only the technical detail
needed to distinguish routes and define the next verification gate.

### Stage 5: Design full-problem modeling routes

Use `pipeline-pattern-matcher`.

Provide at least three routes:

1. Conservative and stable route.
2. Moderate innovation route.
3. High-risk high-reward route.

Each route must include:

1. Overall modeling pipeline.
2. Role of each subproblem.
3. Why the selected model type fits each subproblem.
4. Horizontal comparison with at least one plausible alternative route or model.
5. How each stage supports the next stage and the final conclusion.
6. Innovation contribution and evidence needed to support it.
7. Code implementation difficulty.
8. Paper presentation value.
9. Main failure risks and backup route.

At this stage, provide a compact route-hypothesis diagram or table that shows
each question, candidate model family or unresolved tactical choice, its role,
expected input and output, downstream use, and the evidence that will determine
the detailed model. Mark all untested choices as provisional.

### Stage 6: Design subproblem models

Use the appropriate modeling expert Skills.

Examples:

- Use `evaluation-modeling-expert` for evaluation, ranking, scoring, indicator systems, and scheme selection.
- Use `prediction-modeling-expert` for forecasting, regression, trend prediction, and risk prediction.
- Use `optimization-modeling-expert` for resource allocation, routing, scheduling, location selection, and constrained optimization.

Work on one question at a time. For each candidate subproblem model, specify:

1. Why this model is suitable.
2. Inputs.
3. Outputs.
4. Variables.
5. Assumptions.
6. Core formulas.
7. Algorithm.
8. Required data.
9. Risks and limitations.
10. Detailed derivation from the real object, mechanism, data structure, or decision rule to the mathematical formulation.
11. Algorithm initialization, parameter roles, stopping rule, feasibility repair, numerical risks, and complexity when applicable.
12. Baseline or plausible alternative used for comparison.
13. Evidence that would promote, revise, branch, or reject the candidate.

Do not treat this design as accepted merely because it is mathematically
complete. It must still pass interface checks, reproducible tests, result
sanity checks, paper-evidence planning, and human review.

### Stage 7: Check model interfaces

Use `model-interface-auditor`.

This is an internal quality-control stage, not the front-stage language for designing or writing the paper. In team discussion and paper text, prefer natural modeling terms such as model fit, parameter transfer, result use, evidence chain, question-to-question support, and final conclusion support. Use interface checks to find hidden handoff errors after candidate routes exist.

Check:

1. Whether each model has clear input and output.
2. Whether the output of one stage is used by the next stage.
3. Whether the models form a coherent chain.
4. Whether any model is decorative.
5. Whether conclusions from subproblems jointly support the final answer.

### Stage 8: Test feasibility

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

If multiple models or algorithms are plausible, test or design tests for the baseline, moderate innovation, and high-risk options. Compare whether the added complexity improves task completion, realism, robustness, or paper value.

For the active question, compare all serious candidates on the same data split,
constraints, metrics, and output definitions. Record failures as evidence. A
candidate may be promoted to `current_best` only after the comparison shows why
it is preferable for this question and after its outputs pass the required
constraint, numerical, professional-range, and interpretability checks.

### Stage 9: Promote the current-best question baseline and update the route

Compare routes by:

1. Mathematical validity.
2. Domain fit.
3. Innovation contribution and horizontal advantage.
4. Data availability.
5. Reproducibility.
6. Interpretability.
7. Visualization potential.
8. Paper-writing clarity.
9. Time risk.

Then choose for the active question:

1. Current-best model and algorithm baseline.
2. Backup candidate and explicit fallback trigger.
3. Abandoned candidates and reasons.
4. Versioned input-output contract for downstream questions.
5. Changes required in the full-problem route hypothesis.

Freeze the baseline only after its formal results and question-level delivery
package have passed human review. The whole-problem route becomes final only
after all questions and their cross-question handoffs have been accepted.

### Stage 10: Produce formal results

Use `code-reproduction-orchestrator` as the code commander when turning the
current-best question baseline into project code. It may begin question-level
organization before the whole-problem route is final, but must label provisional
and frozen artifacts clearly.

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

After generating formal results, compare outputs against the original task requirements, expected ranges, professional literature or real-world constraints when available, and the planned paper conclusions. If results do not complete the task or are unrealistic, return to feasibility testing, model tuning, alternative algorithms, or route selection.

Formal results are not complete until the active question has a versioned
artifact manifest that maps its model decision, core code, inputs, outputs,
figures, tables, paper claims, audit evidence, and downstream contract.

### Stage 11: Design figures and tables

Use `visualization-designer`.

Every figure or table must support a conclusion.

For each figure or table, specify:

1. Purpose.
2. Required data.
3. Supported conclusion.
4. Location in the paper.
5. Output path.
6. Reproducible code file.

Each included figure has one final approved design. Export that same design in
the file formats needed by Word, LaTeX, paper submission, and teammate transfer;
do not create a separately simplified, rearranged, or restyled messaging
version. If a final figure is unreadable when transferred or placed at paper
width, redesign the final figure itself by splitting panels, enlarging labels,
reducing nonessential detail, or moving secondary evidence to an appendix.

### Stage 11.5: Audit visualization and table evidence

Use `visualization-designer` together with `model-validity-auditor` when figures or tables are central to the argument.

Check:

1. Whether each figure or table supports a specific conclusion.
2. Whether the visual evidence matches code outputs and paper text.
3. Whether route comparison, innovation, robustness, or final recommendations are visually supported when claimed.
4. Whether any figure is decorative, misleading, over-polished, or inconsistent with Chinese mathematical modeling paper style.

### Stage 12: Write the paper

Use `chinese-paper-writer` when writing Chinese mathematical modeling papers.

Before drafting any section, select the active contest profile and apply `03_templates/competition_paper/contest_template_prewrite_gate.md`. The first draft should be written inside the corresponding contest template or template logic, not retrofitted after completion. If the active-year official template status is unclear, stop drafting and complete the official source review first.

Before drafting each question, create a problem-specific writing profile. Read
the current problem statement, accepted model and result evidence, applicable
official post-contest guidance or expert commentary, and relevant officially
verified excellent-paper sections when available. Retrieve structure by the
question's mathematical task, reader questions, evidence type, and role in the
whole-problem chain, not merely by matching an algorithm name or copying a
standard chapter order.

The writing profile must record:

1. active contest and official format constraints;
2. question task combination, such as mechanism, prediction, optimization, evaluation, classification, simulation, decision, or validation;
3. official guidance requirements, cautions, and common-error signals that actually apply;
4. eligible excellent-paper structural strategies and rejected strategies;
5. the reader questions and evidence sequence for every planned subsection;
6. required derivations, algorithm explanations, figures, tables, comparisons, and validation evidence;
7. the intended transition from the previous question and the output passed to the next question;
8. unsupported structures or phrases that must not be imitated.

There is no universal excellent-paper question structure. The standard paper
headings are a compliance skeleton; the internal subsection order must be
adapted to the active question. For example, mechanism, prediction,
optimization, classification, simulation, and decision questions require
different derivation and evidence sequences. When official commentary and an
excellent paper disagree, preserve the conflict and prioritize the current
problem requirements, validity, and official guidance over imitation.

Draft the paper by question, with a human checkpoint before each question is inserted into the full paper template. For each question, first write and review:

1. problem restatement for that question;
2. problem analysis;
3. assumptions and symbols;
4. model establishment and solution;
5. results and analysis.

Use `chinese-paper-writer/templates/question_section_review_packet.md` and `chinese-paper-writer/checklists/question_section_human_review_checklist.md` for this checkpoint. The abstract, model establishment and solution, and results and analysis are high-priority human-review sections. Do not assemble the full first draft until each question packet has been accepted.

Each question-level review packet must also use `chinese-paper-writer/templates/question_evidence_package_template.md` and include:

1. the concrete analysis or derivation process, not only the final model;
2. necessary schematic, mechanism, geometry, data-exploration, algorithm-flow, comparison, or sensitivity figures when they improve understanding;
3. core decision or result tables;
4. constraint, feasibility, sanity, or output-template audit tables when applicable;
5. written interpretation of every included figure and table;
6. a claim-evidence map linking conclusions to formulas, analysis, figures, tables, code, and data.

Do not accept a monotonous formula-only or prose-only question packet when the reasoning or result requires visual and tabular evidence. Figures and tables must be necessary, reproducible, clearly labeled, and logically consistent with the text; decorative visuals do not satisfy this requirement.

The model and algorithm explanation must be detailed enough for another team
member to reconstruct the reasoning and implementation. It should explain the
real-object-to-variable mapping, derivation path, parameter meaning and source,
complete formulation, algorithm choice, initialization, iteration or search
logic, stopping rule, feasibility handling, complexity, numerical risks,
baseline comparison, and result checks whenever those items apply. Do not
replace this explanation with a model name, software name, or pseudocode alone.

Markdown may be retained as a traceable intermediate source, but it is not the
question-level final delivery. Before asking for human acceptance, produce and
quality-check all of the following unless the active contest or user explicitly
requires a different set:

1. a formatted Word question section (`.docx`);
2. an editable LaTeX source (`.tex`);
3. a successfully compiled PDF (`.pdf`);
4. the single set of final approved figures and tables used by both formats;
5. core runnable code, key results, run instructions, and audit evidence;
6. a semantic-parity check across Word, LaTeX, PDF, figures, tables, numerical claims, and references;
7. a versioned final-delivery manifest and human-review record.

If a necessary authoring, formula, rendering, OCR, compilation, or analysis
dependency is missing, report the missing dependency, its quality or
reproducibility impact, and the installation cost or risk to the user before
installing anything or using a substitute. Do not choose a lower-quality
fallback merely to keep the pipeline moving. An already available equivalent
or higher-quality backend may be used only after its output has passed the same
semantic and visual checks.

Save the accepted snapshot by default under
`04_projects/<project_name>/11_question_deliverables/Q<k>/v<n>/`. Before moving
to the next question, list every final artifact for the human reviewer and wait
for explicit acceptance. Do not label a question `frozen_baseline` while any
required artifact is missing, contains placeholders, fails to render or
compile, contradicts the results, or has not been accepted.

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

For optimization questions, the reviewed model-establishment section must follow:

```text
decision variables
-> constraints with individual explanations
-> objective function
-> consolidated max/min + s.t. formulation containing all core constraints
-> model analysis
-> solution method
```

The consolidated formulation is mandatory for optimization problems. Do not proceed to the solver when the paper has not analyzed model type, variable coupling, constraint roles, computational difficulty, solver suitability, and required feasibility checks.

After all accepted question packets have been inserted and the main body is complete, write or revise the abstract as a whole-paper distillation, not as an early problem-by-problem plan. Submit the abstract for human review before finalizing the first full draft. Use `research-paper-writing` for paragraph logic and claim-evidence mapping, `nature-polishing` only for language-level refinement, and the `chinese-paper-writer` competition abstract template/checklist as the final style gate.

When a relevant same-type excellent paper or official training sample exists, use its structure and competition-style expression as a reference for section organization, problem-analysis rhythm, model-result-conclusion flow, and figure/table placement. Do not copy wording, parameters, or unsupported claims.

Do not treat an official excellent paper as uniformly strong prose. Use
passage-level source eligibility and reject vague evaluation, unsupported
praise, formula narration, and method lists even when they appear in an
official excellent paper. Project and practice papers may be used as negative
or evidence-chain cases, but must not establish positive excellent-paper
language norms. `04_projects/WZU2026_A_EV_Battery` is explicitly excluded from
positive excellent-paper language learning.

For every major section, use the complete writing learning loop before human
review:

```text
retrieve relevant writing strategies
-> create a section writing blueprint
-> assign paragraph roles and evidence
-> draft paragraph by paragraph
-> reverse-outline the draft
-> compare with relevant excellent-paper strategies
-> revise
```

Writing strategies must be retrieved by rhetorical job, evidence type,
question-chain role, and unsuitable conditions. Do not force a same-paper or
same-model pattern when its writing function does not fit. Mechanical audits
may check artifact completeness and anti-copy boundaries, but human review
remains responsible for language naturalness, information density, and
persuasiveness.

For high-priority sections, compare an ordinary readable draft and an enhanced
draft using the same fact/evidence packet. Anonymize the drafts, score task and
claim clarity, sentence-group progression, model/formula explanation, evidence
interpretation, information density, terminology, boundary control, and
competition-style naturalness, then require human acceptance before release.

### Stage 12.5: Create and synchronize the final paper flowchart

Use `paper-flowchart` after the main paper is mostly complete and before the final validity audit.

The final paper flowchart is a visual synopsis of the actual paper, not the early Stage 5 route diagram. Stage 5 may use a route table or route draft to compare candidate routes; Stage 12.5 must read the selected paper narrative and synchronize the final draw.io flowchart with the written model-result-conclusion chain.

Required outputs:

1. A manuscript-flow synchronization outline that maps paper sections to flowchart nodes, evidence/results, conclusions, and cross-question links.
2. A final editable draw.io source file.
3. Local-detail draw.io diagrams when geometry derivation, algorithm iteration, model handoff, dynamic programming, uncertainty propagation, or route coverage cannot be shown clearly in the total chart.
4. A final flowchart audit report or completed checklist.
5. SVG/PDF exports only when an actual export command or GUI export has been run.

For project work, save outputs inside the project by default:

- `04_projects/<project_name>/08_paper/figures/final-flow-outline.md`
- `04_projects/<project_name>/08_paper/figures/final-flow.drawio`
- `04_projects/<project_name>/08_paper/figures/final-flow.svg`
- `04_projects/<project_name>/08_paper/figures/final-flow.pdf`
- `04_projects/<project_name>/09_audit/final_flowchart_audit.md`

Use root-level `paper/figures/` only for global, template, or non-project work.

Stage 12.5 checkpoint:

1. Every total-flowchart node maps to an actual paper section, formula, table, figure, algorithm, result, transition, or conclusion.
2. The flowchart follows the final paper's actual narrative order and terminology.
3. Cross-question links show real parameter transfer, result use, comparison, or conclusion support.
4. Generic, unsupported, or early-route-only nodes are removed.
5. The flowchart remains readable at paper width.

### Stage 12.8: Check official paper format and submission artifacts

Use the active contest profile and `03_templates/competition_paper/official_format_compliance_checklist.md`.

This stage checks final official formatting and submission compliance. It does not replace the Stage 12 prewrite template gate, mathematical validity, result reproducibility, or paper logic review.

Check:

1. Whether the active-year official rules, paper-format file, summary sheet, or hosted template have been captured and marked as mandatory, reference-only, or unclear.
2. Whether title pages, abstract or summary pages, team/control number rules, anonymity rules, language rules, page limits, file-size limits, and file formats match the active-year official source.
3. Whether required result workbooks, csv/txt files, support materials, code, or AI-use disclosures are present when required.
4. Whether reference-only templates have not overridden mandatory official rules.
5. Whether exact submitted filenames, sizes, and final audit status are recorded.

Stage 12.8 checkpoint: the final paper package should be format-compliant according to the current official source before entering the final validity audit.

### Stage 13: Final audit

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
8. Whether there is blind imitation from official sources, excellent papers, or official post-contest guidance.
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
- `04_projects/<project_name>/11_question_deliverables/`

Use root-level `06_outputs/` only for global outputs, template tests, cross-project summaries, or non-project tasks.

Skill-level output instructions must follow this project-first rule. If a Skill mentions a root-level `06_outputs/` path, interpret it as the fallback for global or non-project tasks unless the Skill explicitly says otherwise.

---

## 9. Writing requirements

1. The abstract must be written or revised after the main body is complete. It should distill the whole paper's problem, model chain, core results, validation evidence, and conclusion, rather than list each subproblem mechanically.
2. Avoid unsupported claims such as “the result is good” or “the model is robust”.
3. Every conclusion must be traceable to data, formulas, experiments, figures, tables, or references.
4. Do not overstate model performance.
5. Explain limitations honestly.
6. Make subproblems connected through data flow, model flow, and conclusion flow.
7. If using `research-paper-writing`, `nature-polishing`, or `nature-figure`, adapt their suggestions to Chinese mathematical modeling competition style before finalizing.

---

## 10. Completion criteria

For each official-source training sample, the completed output should include:

1. One case study.
2. Several knowledge cards.
3. Updated index files.
4. Updated task-type views.
5. Pipeline pattern updates when applicable.
6. Code reproduction notes and reusable code patterns when appendix code, datasets, or reproducible methods are available.
7. Clear notes on transferable and non-transferable parts.
8. Source verification metadata, including official URL, access date, source type, and confidence level.
9. Official guidance comparison when official post-contest explanation or judging guidance is available.
10. Presentation or abstract-writing pattern updates when genuinely reusable.

For each new competition problem, the completed output should include:

1. Problem understanding summary with question-level preliminary directions.
2. Subproblem task graph with reviewed task tags and dependencies.
3. Domain analysis when needed.
4. Professional-domain modeling baseline when domain facts materially affect model choice.
5. Concise modeling-idea analysis and route hypothesis, including model families, rejected directions, route comparison, unresolved tactical choices, and verification gates without premature final-model claims.
6. At least three provisional route directions: conservative, moderate innovation, and high-risk high-reward.
7. Versioned current-best baselines selected question by question, with detailed model and algorithm design, candidate comparison, input, output, downstream use, figure/table plan, verification evidence, fallback, and route-hypothesis update.
8. Model interface or internal handoff audit.
9. Feasibility comparison results for baseline, enhanced, or high-risk options when applicable.
10. Code architecture, run commands, artifact manifest, and run result review from `code-reproduction-orchestrator`.
11. Figure and table plan plus figure/table evidence audit.
12. Contest-template prewrite note, problem-specific writing profile, accepted question-level writing packets, and paper first draft with model-result-conclusion evidence links when writing is requested.
13. Final paper flowchart outline, editable draw.io source, and flowchart audit after the main paper is mostly complete.
14. Official paper-format and submission-artifact compliance checklist when a paper package is prepared for submission.
15. For each accepted question, a versioned delivery package containing the formatted DOCX, editable TeX, compiled PDF, one canonical set of final figures and tables, core code, key results, audit evidence, semantic-parity record, artifact manifest, and human acceptance record.
16. Final validity audit with task-completion, reasonableness, reproducibility, and rollback decision.
16. AI usage record when required.

For each reusable presentation or writing pattern, the completed output should include:

1. Source verification metadata when the pattern comes from official materials.
2. Storage in the proper Skill support layer:
   - abstract and Chinese paper expression patterns: `chinese-paper-writer/references/`, `templates/`, or `checklists/`
   - figure and table design patterns: `visualization-designer/references/`, `templates/`, or `checklists/`
   - high-quality scientific language and argument-structure foundations: `nature-polishing`, filtered through `chinese-paper-writer`
   - high-quality figure evidence logic, layout, export, and QA foundations: `nature-figure`, filtered through `visualization-designer`
3. A note on what should not be generalized to competition papers.


## 11. Skill system evolution

All Skills in this repository are allowed to evolve through official-source training, official post-contest guidance, excellent-paper analysis, and modeling-project review.

When the reusable experience comes from an external Skill, plugin Skill, GitHub repository, public agent project, or third-party source, use `external-skill-integrator` first to decide the integration level. Then use `skill-evolution-manager` to decide whether approved knowledge should update Knowledge Cards, Pipeline Patterns, Skill support files, `SKILL.md`, or a new Skill.

After each official-source training sample, official post-contest guidance note, excellent paper, or practice project, use `skill-evolution-manager` to decide whether new knowledge should update:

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

## 12. Official-source requirement for paper training

When analyzing an excellent paper, the official problem statement should be provided whenever available. When using official post-contest guidance, official solution notes, or judging commentary, record them as a separate source type rather than blending them into the excellent paper.

A complete training sample should include:

1. Official problem statement.
2. Official excellent paper.
3. Attachments, datasets, or supplementary materials when available.
4. Any known competition metadata such as year, contest, problem ID, and award level.
5. Official post-contest guidance, official solution notes, or judging commentary when available.
6. Source URL, access date, source organization, source type, and confidence level.

When the official problem statement is available, the case study must compare the paper against the original problem requirements.

The analysis must check:

1. Whether the paper correctly understands the original problem.
2. Whether all required subproblems are addressed.
3. Whether the paper changes, simplifies, or ignores any requirement.
4. Whether the model pipeline serves the original problem rather than only the author's restatement.
5. Whether the final conclusions answer the original problem.

If the official problem statement is not available, clearly mark the analysis as based only on the paper's own restatement and reduce confidence in judgments about problem fit.

If official guidance is not available, do not infer organizer intent from unofficial discussions. If guidance is available, distinguish:

1. What the official source explicitly says.
2. What an official excellent paper actually does.
3. What this repository extracts as reusable knowledge.
4. What remains a case-specific choice and should not update Skills.

## Input completeness and evidence verification

Before generating a Case Study, record input completeness.

The analysis must check:

1. Whether the official problem statement exists and is readable.
2. Whether the official excellent paper exists and can be text-extracted.
3. Whether attachments or datasets exist.
4. Whether official result templates such as xlsx, csv, or txt are required.
5. Whether the paper provides actual result files, code, or supplementary materials.
6. Whether paper tables can be verified against result files.
7. Whether the paper is text-based or scanned.
8. Whether official post-contest guidance exists and is from an official source.
9. Whether official guidance can be separated from unofficial commentary or reposted material.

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

Use `git-publish-orchestrator` for branch, staging, commit, push, and pull-request publication work in this repository.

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

## Paper flowchart policy

This project uses draw.io / diagrams.net as the only formal diagram format for mathematical modeling paper flowcharts.

The final paper flowchart should be created only after the main paper is mostly complete.

Do not generate a generic modeling template.

Use excellent-paper templates as layout grammar, not as the source of paper logic.

For mixed-type problems, first extract the paper's actual node-edge route, then select a matching layout prototype only when it helps express that route. Add branches, lanes, loops, validation bands, or local-detail diagrams only when the paper logic requires them. The prototype must not force a relation that is absent from the paper.

Before creating the final flowchart, Codex must read the paper or outline and extract:

- problem decomposition;
- data preprocessing steps;
- model names;
- solving algorithms;
- validation methods;
- sensitivity analysis;
- final conclusions.

Every node in the final flowchart must correspond to a real section, formula, table, algorithm, result, or discussion in the paper.

## Flowchart file location

For project work, store source and outline files in:

`04_projects/<project_name>/08_paper/figures/`

Use:

- `04_projects/<project_name>/08_paper/figures/final-flow.drawio`
- `04_projects/<project_name>/08_paper/figures/final-flow-outline.md`

Use root-level `paper/figures/` only for global, template, or non-project work.

The `.drawio` file is the editable source.
The `.md` outline records the extracted node-edge logic.

The exported files should be created manually from draw.io / diagrams.net:

- `04_projects/<project_name>/08_paper/figures/final-flow.svg`
- `04_projects/<project_name>/08_paper/figures/final-flow.pdf`

Use PDF for LaTeX.
Use SVG for Word or Markdown.

## Draw.io workflow

When asked to create or revise the final paper flowchart:

1. Read the current paper or outline.
2. Extract the actual modeling route.
3. Select a matching layout prototype only after the route is extracted; do not require a primary skeleton.
4. Add secondary modules when the paper is mixed-type.
5. Produce a node-edge outline first in the project-first path.
6. Record the selected prototype, adaptations, and paper-overrides-prototype decisions in the outline.
7. Check whether each node is supported by the paper.
8. Remove unsupported or generic nodes.
9. Generate or update the project-first `final-flow.drawio`.
10. Do not claim that SVG/PDF export is complete unless an actual export tool was run.
11. If no draw.io export CLI is available, tell the user to open `final-flow.drawio` in diagrams.net / draw.io and export manually.
12. Report changed files, uncertain nodes, and manual refinement suggestions.

## Draw.io commands

- Render SVG: `npm run diagram`
- Render PDF: `npm run diagram:pdf`
- Render SVG and PDF: `npm run diagram:export`

## Flowchart quality rules

The final flowchart must:

- be suitable for a formal mathematical modeling paper;
- show the real cross-question relations when the paper has multiple subproblems, without forcing separate question containers;
- show the paper's actual dependency, comparison, transfer, recomputation, or conclusion chain instead of forcing a generic linear route;
- use concise Chinese labels;
- avoid vague labels such as “建立模型”, “求解模型”, “分析结果” unless no specific method is available;
- prefer concrete paper-specific mathematical labels;
- include only evidence-backed nodes and keep the visible graph readable at paper width;
- use grouped modules;
- use lanes, validation bands, or local-detail diagrams when one total flowchart would become overloaded;
- use restrained colors;
- avoid excessive gradients, icons, shadows, and decoration;
- remain readable when scaled to paper width.

