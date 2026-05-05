---
name: case-study-analyzer
description: Analyze an excellent mathematical modeling paper together with the official problem statement when available, focusing on problem fit, subproblem decomposition, modeling pipeline, data flow, model interfaces, narrative logic, transferable experience, and non-transferable parts.
---

# Case Study Analyzer

Use this skill when the user asks to analyze an excellent mathematical modeling paper.

Whenever available, analyze the excellent paper together with the official problem statement and attachments.

## Goal

Create a full-problem case study that explains how the paper handles the original competition problem.

The analysis must not only summarize the paper. It must compare the paper against the official problem requirements and judge whether the paper's decomposition, models, data flow, and conclusions actually answer the original problem.

## Required inputs

Preferably use:

1. Official problem statement.
2. Excellent paper.
3. Attachments, datasets, or supplementary files.
4. Competition metadata such as contest, year, problem ID, and award level.

If the official problem statement is missing, state clearly:

"This analysis is based only on the paper's own problem restatement, so judgments about problem fit have lower confidence."

## Required analysis

Produce the following sections:

1. Official problem requirements.
2. Paper's interpretation of the problem.
3. Comparison between official problem requirements and paper response.
4. Problem background and real-world essence.
5. Overall objective.
6. Subproblem decomposition.
7. Whether each original requirement is addressed.
8. Logical relation among subproblems.
9. Overall modeling pipeline.
10. Data flow and result flow.
11. Model interface analysis.
12. Paper narrative structure.
13. Full-problem strengths.
14. Full-problem risks and weaknesses.
15. Transferable experience.
16. Non-transferable parts.
17. Recommended knowledge cards.
18. Confidence and limitations of this analysis.

## Required comparison table

Use this table when the official problem statement is available:

| Official requirement | Paper response | Fully addressed? | Evidence | Risk |
|---|---|---|---|---|

## Required subproblem table

| Subproblem | Official requirement | Paper's mathematical task | Input | Output | Later use |
|---|---|---|---|---|---|

## Required model interface table

| Previous module | Output | Next module | Interface method | Natural or not | Risk |
|---|---|---|---|---|---|

## Rules

- Do not classify the whole paper into one exclusive problem type.
- Do not assume the paper's problem restatement is identical to the official problem statement.
- Do not copy large passages from the source paper.
- Distinguish official problem requirements from the paper author's interpretation.
- Mark uncertain claims as uncertain.
- Do not fabricate model details, formulas, data, references, or results.
- If a model, dataset, formula, or conclusion appears only in the paper but not in the official problem statement, state that clearly.
- If the paper simplifies, changes, ignores, or merges official requirements, identify that explicitly.
- Focus on coherence: how subproblems, models, data, results, and conclusions connect.

## Supporting files

Use these supporting files when needed:

- references/problem_paper_comparison_rules.md
- templates/case_study_output_template.md
- checklists/case_study_review_checklist.md

## Output location

Save the result under:

02_knowledge_base/01_case_studies/

Use a descriptive filename, for example:

CUMCM_2023_C_paper_A_case_study.md
