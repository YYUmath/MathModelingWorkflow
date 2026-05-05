---
name: case-study-analyzer
description: Analyze an excellent mathematical modeling paper as a full-problem case study, focusing on problem decomposition, modeling pipeline, data flow, model interfaces, narrative logic, transferable experience, and non-transferable parts.
---

# Case Study Analyzer

Use this skill when the user asks to analyze an excellent mathematical modeling paper before extracting reusable knowledge cards.

## Goal

Create a full-problem case study that explains how the paper handles the whole modeling problem coherently.

Do not only list models. Explain why the paper is organized in that way and how the subproblems, data, models, results, and conclusions connect.

## Required output

Produce the following sections:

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

## Rules

- Do not classify the whole paper into one exclusive problem type.
- Do not copy large passages from the source paper.
- Distinguish source-paper content from your summary.
- Mark uncertain claims as uncertain.
- Do not fabricate model details, formulas, data, references, or results.
- Focus on coherence: how subproblems, models, data, results, and conclusions connect.

## Output location

Save the result under:

`02_knowledge_base/01_case_studies/`

Use a descriptive filename, for example:

`CUMCM_2023_C_paper_A_case_study.md`
