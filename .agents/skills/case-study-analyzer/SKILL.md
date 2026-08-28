---
name: case-study-analyzer
description: Analyze an official-source mathematical modeling training sample, especially an official excellent paper together with the official problem statement and post-contest guidance when available, focusing on input completeness, artifact verification, evidence confidence, problem fit, subproblem decomposition, modeling pipeline, data flow, model interfaces, transferable experience, and non-transferable parts.
---

# Case Study Analyzer

Use this skill when the user asks to analyze an official-source mathematical modeling training sample, especially an official excellent paper.

Whenever available, analyze the excellent paper together with the official problem statement, attachments, result templates, and official post-contest guidance.

## Goal

Create a full-problem case study that explains how the paper handles the original competition problem.

The analysis must compare the paper against official problem requirements and verify evidence quality whenever possible.

## Required inputs

Preferably use:

1. Official problem statement.
2. Official excellent paper.
3. Attachments, datasets, or supplementary files.
4. Official result templates when required.
5. Paper result files, code, or supplementary materials when available.
6. Competition metadata such as contest, year, problem ID, and award level.
7. Official post-contest guidance, solution notes, or judging commentary when available.

If the official problem statement is missing, state clearly:

"This analysis is based only on the paper's own problem restatement, so judgments about problem fit have lower confidence."

## Required input completeness check

Before the Case Study content, record:

1. Whether the official problem statement exists and is readable.
2. Whether the official excellent paper exists and can be text-extracted.
3. Whether the paper is text-based or scanned.
4. Whether attachments exist.
5. Whether official result templates exist.
6. Whether paper result files exist.
7. Whether code or supplementary materials exist.
8. Whether paper body tables can be verified against result files.
9. Whether official post-contest guidance exists and is from an official source.

## Scanned paper rule

If the paper is scanned, state:

1. Reading method.
2. Verifiable page range.
3. Unverified content.
4. Confidence reduction reason.

Do not claim full verification when only partial pages are readable.

## Artifact verification rule

If the official problem requires xlsx, csv, txt, or other output files, distinguish:

1. Official template exists.
2. Paper actual result file exists.
3. Paper body table and result file are consistent.
4. Unable to verify.

If unable to verify, reduce evidence confidence.

## Required analysis

Produce the following sections:

1. Input completeness check.
2. Official problem requirements.
3. Paper's interpretation of the problem.
4. Comparison between official problem requirements and paper response.
5. Artifact verification.
6. Evidence confidence.
7. Problem background and real-world essence.
8. Overall objective.
9. Subproblem decomposition.
10. Whether each original requirement is addressed.
11. Logical relation among subproblems.
12. Overall modeling pipeline.
13. Data flow and result flow.
14. Model interface analysis.
15. Paper narrative structure.
16. Excellent-paper writing anatomy when the source is an excellent paper.
17. Full-problem strengths.
18. Full-problem risks and weaknesses.
19. Transferable experience.
20. Non-transferable parts.
21. Recommended knowledge cards.
22. Confidence and limitations.

## Required comparison table

| Official requirement | Paper response | Fully addressed? | Evidence source | Risk |
|---|---|---|---|---|

## Required artifact verification table

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|

## Required evidence confidence table

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|

## Rules

- Do not classify the whole paper into one exclusive problem type.
- Do not assume the paper's problem restatement is identical to the official problem statement.
- Do not copy large passages from the source paper.
- Distinguish official problem requirements from the paper author's interpretation.
- Mark uncertain claims as uncertain.
- Do not fabricate model details, formulas, data, references, result files, or results.
- If a model, dataset, formula, artifact, or conclusion appears only in the paper but not in the official problem statement, state that clearly.
- If the paper simplifies, changes, ignores, or merges official requirements, identify that explicitly.
- If artifacts cannot be verified, reduce confidence.
- Focus on coherence: how subproblems, models, data, results, and conclusions connect.
- When the source is an excellent paper, analyze writing strategy at paper,
  section, paragraph, sentence-group, and evidence-placement levels. Do not
  reduce writing analysis to a general statement such as "the structure is
  clear."
- Extract rhetorical moves and organization decisions, not reusable original
  wording. OCR-derived text may support structural analysis, but it must not be
  treated as an exact language exemplar.
- Assign sampled passages a language source role. Official excellent-paper
  status alone does not permit positive language evidence; page-image and
  passage-quality screening are required.
- Project and practice papers may support negative language, evidence-chain,
  and revision-test analysis, but do not count as positive excellent-paper
  language evidence by default.
- Mark each candidate writing strategy with its trigger, evidence source,
  transferability, unsuitable conditions, and blind-imitation risk.

## Supporting files

Use these supporting files when needed:

- references/problem_paper_comparison_rules.md
- references/evidence_and_artifact_verification_rules.md
- templates/case_study_output_template.md
- references/excellent_paper_writing_anatomy.md
- templates/writing_anatomy_section_template.md
- checklists/case_study_review_checklist.md
- `../chinese-paper-writer/references/language_learning_source_eligibility.md`
- `../chinese-paper-writer/templates/language_source_eligibility_record.md`
- `../../../02_knowledge_base/00_indices/nature_skills_latest_integration_2026-08-28.md` for optional external paper-reading, citation, and reference-verification practices.
- `references/source_grounded_paper_reading_localization.md`

The external paper-reading and citation practices may improve source records,
claim attribution, and reading notes. They do not make a non-official source
into official guidance and do not weaken the input-completeness or evidence-
confidence rules above.

## Output location

Save the result under:

02_knowledge_base/01_case_studies/

Use a descriptive filename, for example:

CUMCM_2023_C_paper_A_case_study.md
