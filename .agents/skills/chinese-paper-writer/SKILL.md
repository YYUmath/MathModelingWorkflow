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
- Treat the abstract, model establishment and solution, and results and analysis as high-priority human-review sections.
- Do not submit monotonous text-and-formula sections for human review when diagrams, result tables, comparisons, or constraint checks are necessary to make the reasoning clear and persuasive.
- For optimization problems, write the model section in this order: decision variables, constraints, objective function, consolidated `max/min + s.t.` formulation, model analysis, and solution method.
- Every optimization paper section must include a consolidated formulation containing the objective and all core constraints; separate constraint explanations do not replace it.
- Write or revise the abstract after the main body is complete. Use the competition abstract reference, template, and checklist when available.
- For competition abstracts, use the fixed surface structure `overall opening + one paragraph for each top-level question + optional final validation/conclusion paragraph`. Keep subquestions, parallel branches, shared models, and scenario variants inside their corresponding top-level question paragraph.
- For CUMCM-style multi-question papers, default to one abstract paragraph per question. Each question paragraph should state the task, model or method, solution process, and principal result; preserve cross-question links without replacing the question-level paragraph structure with a single model-chain narrative.
- Before drafting an abstract, build one question-level content packet for every top-level question: target, modeling basis, constructed mathematical object, solving action, principal result, result interpretation, and downstream use. Do not draft directly from section titles or model names.
- In an abstract, an algorithm name must be accompanied by the action it performs, and a numerical result must be accompanied by its meaning, comparison, decision implication, or applicable condition.
- Before submitting an abstract for human review, run `scripts/audit_competition_abstract.py` when the abstract is available as Markdown or text. Treat its structural findings as a hard gate and its content findings as revision prompts; the script does not replace evidence review or human judgment.
- Use modeling-facing language such as model fit, comparative advantage, parameter transfer, result use, evidence chain, and final conclusion support; avoid making backend interface vocabulary the main paper expression.
- When using `research-paper-writing`, `nature-polishing`, or `nature-figure` as references, adapt them to Chinese mathematical modeling competition style and evidence constraints.
- When writing a first draft, include section skeleton, question-level model paragraphs, result explanations, figure/table placeholders, limitation notes, and claim-evidence links.
- For each question, use `templates/question_section_review_packet.md` and `checklists/question_section_human_review_checklist.md` before inserting the question into `templates/competition_paper_first_draft_outline.md`.
- Do not imitate an excellent paper's exact phrasing, parameter choices, thresholds, or unsupported novelty claims.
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

## Complete writing learning loop

### Before drafting

1. State the section job and the reader question.
2. Retrieve relevant writing strategy cards and excellent-paper anatomy notes.
3. Reject strategies whose unsuitable conditions match the current section.
4. Build a paragraph-role plan and assign evidence, figures, and tables.
5. Define how the section receives information from the previous section and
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

## Supporting files

- `references/competition_abstract_writing.md`
- `references/excellent_abstract_style_patterns.md`
- `references/nature_polishing_localization.md`
- `references/model_choice_and_innovation_writing.md`
- `references/competition_paper_structure_and_paragraph_moves.md`
- `references/competition_chinese_rhetorical_moves.md`
- `references/excellent_paper_strategy_retrieval_and_localization.md`
- `references/language_learning_source_eligibility.md`
- `references/enhanced_competition_language_quality_rubric.md`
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
- `checklists/abstract_competition_style_checklist.md`
- `checklists/excellent_paper_style_reference_checklist.md`
- `checklists/question_section_human_review_checklist.md`
- `checklists/section_structure_language_review_checklist.md`
- `checklists/language_quality_release_gate.md`
- `scripts/audit_writing_learning_artifact.py`
- `scripts/audit_competition_abstract.py`
