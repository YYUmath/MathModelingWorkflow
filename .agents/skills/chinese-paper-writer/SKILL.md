---
name: chinese-paper-writer
description: Use when drafting or revising Chinese mathematical modeling paper sections, especially competition abstracts, question-level sections, model-result explanations, and final paper text.
---

# Chinese Paper Writer

Use this skill when writing or revising Chinese mathematical modeling paper sections.

## Goal

Write rigorous Chinese mathematical modeling text that connects problem analysis, model construction, results, and conclusions.

Use `nature-polishing` as the high-quality scientific writing foundation when a task needs stronger argument structure, paragraph logic, reader workflow, hedging, or academic expression. This skill remains the Chinese mathematical modeling paper entry and final gate.

When a relevant same-type official excellent paper or training sample exists, use its section organization, problem-analysis rhythm, model-result-conclusion flow, and figure/table placement as style references. Do not copy wording, parameters, model claims, or conclusions.

Official excellent-paper status does not make every passage a positive language
benchmark. Apply `references/language_learning_source_eligibility.md` before
using a passage for language learning. Project and practice papers may be
negative or evidence-chain cases, but do not count them as positive excellent-
paper language evidence by default. In particular,
`04_projects/WZU2026_A_EV_Battery` is not a positive language-learning source.

Use the complete writing learning loop for major sections:

```text
retrieve relevant writing strategies
-> create section writing blueprint
-> assign paragraph roles and evidence
-> draft paragraph by paragraph
-> reverse-outline the draft
-> compare with relevant excellent-paper strategies
-> revise
-> submit for human review
```

The reusable unit is a rhetorical move or structural decision, not an
excellent-paper sentence.

## Problem-specific writing architecture

Before drafting each question, complete
`templates/problem_specific_question_writing_profile.md`.

Build the profile from the active problem statement, accepted model and result
evidence, applicable official guidance or expert commentary, and eligible
official excellent-paper sections when available. Retrieve by mathematical
task, reader question, evidence type, and question-chain role. Do not select a
structure merely because another paper uses the same algorithm name.

The standard paper headings are a compliance skeleton, not a universal
excellent-paper internal structure. Mechanism, prediction, optimization,
evaluation, classification, simulation, decision, and validation questions
need different subsection sequences. When several task types coexist, design a
sequence that answers the current reader questions without mechanically
concatenating multiple templates.

Official commentary may provide requirements, cautions, or common-error
signals. Excellent papers may provide candidate section moves and evidence
placement. Preserve their source roles separately. If they conflict, prioritize
the current problem requirements, validity, and applicable official guidance;
record why a source-paper strategy was rejected.

## Required principles

1. Do not exaggerate model performance.
2. Every conclusion must be supported.
3. Explain variables, formulas, data, figures, and results clearly.
4. Keep subproblems connected.
5. Avoid empty claims.
6. Explain why each major model is chosen, what alternative it improves on, and what innovation value it contributes.
7. Draft the first full paper only after the route, runnable results, figure/table plan, and evidence chain are available.
8. Before drafting the first section, apply the active contest profile and `03_templates/competition_paper/contest_template_prewrite_gate.md`; write inside the corresponding contest template or template logic from the start.
9. Draft by question and require human acceptance before insertion into the full paper template: write one question's restatement, analysis, assumptions/symbols, model establishment and solution, and results/analysis; after review passes, insert that question into the full draft, then continue to the next question.
10. Each question review packet must include a persuasive evidence package: detailed analysis process, necessary explanatory figures, core result tables, feasibility or constraint checks, figure/table interpretation, and claim-evidence mapping.
11. Before drafting a major section, complete
    `templates/section_writing_blueprint.md`. Do not use a section title alone
    as the writing plan.
12. Give every paragraph one explicit role, controlling claim, evidence or
    explanation, and transition job.
13. After drafting, run a reverse outline and excellent-paper strategy
    comparison before human review.
14. Retrieve only writing strategies whose triggers and unsuitable conditions
    match the current problem, section, evidence, and contest profile.
15. Before using an excellent-paper passage for language learning, complete a
    passage-level source-eligibility decision.
16. Before accepting a major section, compare baseline and enhanced drafts
    with the same fact/evidence packet and apply the language-quality release
    gate.
17. Explain the full modeling and algorithm chain at the depth needed for a teammate to reconstruct it: real-object mapping, derivation, complete formulation, parameter meaning and source, algorithm choice, initialization, iteration or search logic, stopping rule, feasibility handling, complexity, numerical risks, baseline comparison, and result checks when applicable.
18. Treat Markdown as an intermediate source or audit artifact, not the only final question-level paper delivery.
19. Before entering the next question, produce a formatted DOCX, editable TeX, compiled PDF, canonical final figures/tables, core code/results/audits, semantic-parity record, final-delivery manifest, and human acceptance record unless the active contest or user explicitly changes the required set.
20. Apply `references/word_formula_backend_policy.md`: use editable OMML with a canonical LaTeX semantic source as the current automated Word default; allow manual MathType refinement, but do not call MathType the unified backend until its batch conversion, object, editability, Word-render and parity gate passes.

## Standard structure

1. Problem restatement.
2. Problem analysis.
3. Assumptions.
4. Symbol description.
5. Model establishment.
6. Model solution.
7. Result analysis.
8. Sensitivity or robustness analysis.
9. Model evaluation and improvement.

## Rules

- Do not write unsupported claims such as “效果较好” unless supported by metrics.
- Do not hide model limitations.
- Do not copy excellent-paper wording.
- Keep terminology consistent.
- Do not draft a generic paper first and retrofit CUMCM, APMCM, MCM/ICM, or other contest formatting at the end.
- Do not generate a full paper draft before question-level writing packets have been reviewed and accepted.
- Do not enter the next question before the current question's final delivery package is listed and explicitly accepted by the human reviewer.
- Treat the abstract, model establishment and solution, and results and analysis as high-priority human-review sections.
- Do not submit monotonous text-and-formula sections for human review when diagrams, result tables, comparisons, or constraint checks are necessary to make the reasoning clear and persuasive.
- For optimization problems, write the model section in this order: decision variables, constraints, objective function, consolidated `max/min + s.t.` formulation, model analysis, and solution method.
- Every optimization paper section must include a consolidated formulation containing the objective and all core constraints; separate constraint explanations do not replace it.
- Write or revise the abstract after the main body is complete. Use the competition abstract reference, template, and checklist when available.
- For competition abstracts, default to the familiar surface structure `overall opening + one evidence-weighted paragraph for each top-level question + optional final validation/conclusion paragraph`. Keep subquestions, parallel branches, shared models, and scenario variants inside their corresponding top-level question paragraph unless the active official template requires otherwise.
- Do not force equal paragraph length, a fixed number of connectors, or an identical sentence sequence across questions. Each question paragraph should expose its decisive task-model-evidence-result chain, and space should follow scoring importance and evidence density.
- Before drafting an abstract, build one question-level content packet for every top-level question: target, modeling basis, constructed mathematical object, solving action, principal result, result interpretation, and downstream use. Do not draft directly from section titles or model names.
- In an abstract, an algorithm name must be accompanied by the action it performs, and a numerical result must be accompanied by its meaning, comparison, decision implication, or applicable condition.
- For data-type questions, also use `references/data_problem_abstract_scoring_alignment.md`. Require the material data condition, problem-specific mathematical object, validation unit/split, primary metric or uncertainty evidence, and decision or downstream meaning whenever applicable; routine preprocessing lists and generic model comparisons do not satisfy this requirement.
- For this team's data-question body sections, use the body architecture in `references/team_progressive_data_writing_profile.md` as the human-accepted default, then adapt subsection order to the current problem and applicable official guidance. This team baseline does not make it a universal excellent-paper rule or pre-approve a future question packet.
- When the active project selects the team's established progressive style, also use `references/team_progressive_data_writing_profile.md`. Begin each question paragraph from its target, basis, inherited result, or mathematical object rather than a bare conclusion; let `首先—其次—再次/在此基础上—最后` expose real steps instead of treating connector count as a scoring rule.
- Before submitting an abstract for human review, run `scripts/audit_competition_abstract.py` when the abstract is available as Markdown or text. Treat its structural findings as a hard gate and its content findings as revision prompts; the script does not replace evidence review or human judgment.
- Use modeling-facing language such as model fit, comparative advantage, parameter transfer, result use, evidence chain, and final conclusion support; keep workflow, backend, delivery, version-state, and interface-contract jargon out of the formal paper unless a term has genuine domain meaning. Run `scripts/audit_competition_paper_language.py` before human review.
- When using `research-paper-writing`, `nature-polishing`, or `nature-figure` as references, adapt them to Chinese mathematical modeling competition style and evidence constraints.
- When writing a first draft, include section skeleton, question-level model paragraphs, result explanations, figure/table placeholders, limitation notes, and claim-evidence links.
- For each question, use `templates/question_section_review_packet.md` and `checklists/question_section_human_review_checklist.md` before inserting the question into `templates/competition_paper_first_draft_outline.md`.
- Do not imitate an excellent paper's exact phrasing, parameter choices, thresholds, or unsupported novelty claims.
- Do not use one year's one excellent paper as the judging standard. Promote an abstract or section-writing rule only after triangulating official guidance/evaluation evidence with multiple independently verified papers or cases; keep single-paper patterns as candidates.
- Do not use a universal paragraph sequence for every section. Mechanism,
  optimization, classification, data-analysis, decision, and validation
  sections have different reader questions and evidence needs.
- Do not polish sentence wording before repairing section job, paragraph
  roles, claim-evidence order, and transitions.
- Do not count connectors, technical terms, or long sentences as proof of
  excellent writing.
- When no mature matching strategy exists, use the evidence chain and current
  section job directly; do not force a weak reference pattern.
- Do not treat an official excellent paper as uniformly strong prose. Reject
  unsupported praise, vague evaluation, formula narration, and weak
  transitions even when they appear in an official excellent paper.
- Do not use project or practice papers to establish excellent-paper language
  norms. Use them only for negative-case diagnosis, evidence-chain checks, or
  before/after revision tests.
- Do not force the same subsection order on different mathematical task types.
- Do not submit model or algorithm explanations that stop at names, software, formulas without derivation, or pseudocode without parameter, feasibility, stopping, complexity, and validation discussion when those details matter.
- Do not allow DOCX, TeX, and PDF outputs to diverge in section structure, equations, figures, tables, numerical claims, references, or conclusion boundaries.

## Complete writing learning loop

### Before drafting

1. Complete the problem-specific question writing profile.
2. State the section job and the reader question.
3. Retrieve relevant official guidance, writing strategy cards, and eligible excellent-paper anatomy notes.
4. Reject strategies whose unsuitable conditions match the current section.
5. Build a paragraph-role plan and assign derivations, algorithm details, evidence, figures, and tables.
6. Define how the section receives information from the previous section and
   what it must pass to the next section.

### During drafting

1. Draft one paragraph for one controlling message.
2. Use rhetorical moves that match the paragraph job.
3. Explain formulas, algorithms, figures, and tables by their role in the
   argument, not by narrating their existence.
4. Close result paragraphs with meaning and boundary, not unsupported praise.

### After drafting

1. Reverse-outline the actual paragraph messages.
2. Check whether every paragraph still performs its planned role.
3. Compare structure and rhetorical moves with relevant excellent-paper
   strategies without comparing exact wording.
4. Revise missing transitions, evidence-first ordering, result explanation,
   and conclusion boundaries.
5. Run the mechanical artifact audit, then submit to human review.
6. For high-priority sections, prepare an anonymized paired comparison and
   apply `checklists/language_quality_release_gate.md`.
7. Generate DOCX, TeX, and compiled PDF from the accepted content, check semantic parity, render or inspect both publication paths, complete `checklists/question_final_release_checklist.md`, and list the full delivery package for human acceptance.

## Supporting files

- `references/competition_abstract_writing.md`
- `references/excellent_abstract_style_patterns.md`
- `references/data_problem_abstract_scoring_alignment.md`
- `references/team_progressive_data_writing_profile.md`
- `references/word_formula_backend_policy.md`
- `references/nature_polishing_localization.md`
- `references/nature_polishing_2026_08_28_localization.md`
- `references/model_choice_and_innovation_writing.md`
- `references/competition_paper_structure_and_paragraph_moves.md`
- `references/competition_chinese_rhetorical_moves.md`
- `references/excellent_paper_strategy_retrieval_and_localization.md`
- `references/language_learning_source_eligibility.md`
- `references/enhanced_competition_language_quality_rubric.md`
- `references/problem_specific_writing_architecture.md`
- `templates/abstract_after_fullpaper.md`
- `templates/model_choice_innovation_paragraph.md`
- `templates/competition_paper_first_draft_outline.md`
- `templates/question_section_review_packet.md`
- `templates/question_evidence_package_template.md`
- `templates/optimization_model_section_template.md`
- `templates/section_writing_blueprint.md`
- `templates/paragraph_revision_packet.md`
- `templates/excellent_paper_comparative_review.md`
- `templates/language_source_eligibility_record.md`
- `templates/blind_language_comparison_packet.md`
- `templates/problem_specific_question_writing_profile.md`
- `templates/question_final_delivery_manifest.md`
- `checklists/abstract_competition_style_checklist.md`
- `checklists/excellent_paper_style_reference_checklist.md`
- `checklists/question_section_human_review_checklist.md`
- `checklists/section_structure_language_review_checklist.md`
- `checklists/language_quality_release_gate.md`
- `checklists/question_final_release_checklist.md`
- `scripts/audit_writing_learning_artifact.py`
- `scripts/audit_competition_abstract.py`
- `scripts/audit_competition_paper_language.py`
