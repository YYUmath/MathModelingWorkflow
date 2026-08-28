---
name: problem-understanding-researcher
description: Use when a mathematical modeling competition problem is first provided and the user needs careful problem reading, requirement extraction, background/domain research, authoritative literature or data search, and a question-by-question understanding before task graph and model selection.
---

# Problem Understanding Researcher

Use this skill as the first competition-stage skill, before `task-graph-classifier`, `domain-knowledge-analyst`, `modeling-idea-analyzer`, and model selection.

## Goal

Read the problem like a competition team at the start: clarify background, hidden information, data conditions, each question's exact target, deliverables, constraints, and success criteria before any model is chosen.

When allowed by contest rules and user context, use web search to gather authoritative background materials, professional literature, standards, reports, and public datasets that help interpret the problem.

## Web Search Boundary

During a live competition:

- Do not search current-year problem discussions, solution posts, answer repositories, social media, forums, CSDN/blog solution notes, chat logs, or copied code.
- Prefer official agencies, standards, textbooks, peer-reviewed papers, government or institutional reports, official data portals, and domain handbooks.
- Record source URL, access date, organization, source type, and how the source affects modeling.
- If browsing is not allowed or not available, provide search keywords and source types the team should verify manually.

## Required Workflow

1. Read the full problem statement and attachments.
2. Identify domain background and specialized terms.
3. Extract explicit deliverables, output formats, and constraints.
4. Parse each question separately: target, input, output, decision object, and required evidence.
5. Mark the preliminary modeling direction of each question, such as evaluation, prediction, optimization, mechanism analysis, simulation, graph/network, classification, data processing, visualization, or writing.
6. Identify implicit requirements: units, time horizon, spatial scope, physical limits, policy constraints, data reliability, and assumptions that cannot be skipped.
7. Search or propose authoritative background, literature, and data sources when needed.
8. Summarize what the problem is really asking without selecting models.
9. Hand off to `task-graph-classifier` and `domain-knowledge-analyst`.

## Required Output

### 1. Problem Reading Summary

- Real-world background:
- Core task:
- Final deliverables:
- Data and attachments:
- Required output files or formats:
- Time, space, unit, or policy constraints:

### 2. Question-by-Question Requirement Table

| Question | What it asks | Preliminary modeling direction | Input available | Output required | Hidden constraints | Success criterion |
|---|---|---|---|---|---|---|

### 3. Background and Literature Notes

| Source | Source type | Key information | Modeling implication | Reliability |
|---|---|---|---|---|

### 4. Modeling Implications Without Model Selection

- Variables likely needed:
- Constraints likely needed:
- Data gaps:
- Domain assumptions to verify:
- Possible task types, without committing to models:

### 5. Handoff

- Send to `task-graph-classifier` for task graph construction.
- Send to `domain-knowledge-analyst` for deeper mechanism and constraint analysis when domain knowledge is material.
- Send to `modeling-idea-analyzer` only after requirements and background implications are clear.

## Rules

- Do not choose models in this skill.
- Mark question direction, but keep it provisional. `task-graph-classifier` may refine or split it later.
- Do not treat background research as proof of contest-specific results.
- Do not fabricate data, literature, standards, or citations.
- Do not hide uncertainty; mark unverifiable information.
- Do not let an excellent-paper pattern replace the current problem's requirements.

## External reference support

When authoritative literature, data, or citation work is needed, consult the
task-to-capability mapping in
`../../../02_knowledge_base/00_indices/nature_skills_latest_integration_2026-08-28.md`.
The latest Nature Skills source snapshot can inform search-query design,
paper-reading records, citation traceability, and source verification, but the
live-competition search boundary above remains controlling.

- `references/literature_research_citation_localization.md`
