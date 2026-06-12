---
name: professional-domain-modeling-expert
description: Use after problem reading, task graph, and domain knowledge analysis when a mathematical modeling problem needs a professional-domain modeling baseline: translating collected literature, standards, industry facts, mechanisms, variables, constraints, and data meaning into question-level modeling directions, formula derivations, mechanism relations, and anti-formula-stacking guidance before general route selection.
---

# Professional Domain Modeling Expert

Use this skill after `domain-knowledge-analyst` and before `modeling-idea-analyzer`.

## Goal

Set the professional modeling tone of the project before mathematical routes are chosen.

This skill turns collected domain knowledge, literature, standards, industry facts, and data meanings into question-level modeling directions, mechanism relations, formulas or derivation sketches, professional constraints, and warnings against formula-stacking.

## Required Workflow

1. Read the problem understanding summary, task graph, domain analysis, and collected sources.
2. For each question, identify the professional-domain interpretation of what is being asked.
3. Extract professional variables, units, mechanisms, constraints, thresholds, scenarios, or empirical relations.
4. Propose formula derivation directions or mechanism relations before naming generic models.
5. Identify which modeling directions are professionally plausible and which are forced or misleading.
6. Mark what evidence is needed before the route can be used.
7. Hand off domain-grounded modeling directions to `modeling-idea-analyzer`.

## Required Output

Use `templates/domain_modeling_baseline_report.md`.

At minimum, provide:

| Question | Professional interpretation | Key domain variables | Mechanism or constraint | Formula or relation sketch | Recommended modeling direction | Formula-stacking risk | Next expert skill |
|---|---|---|---|---|---|---|---|

## Rules

- Do not choose a fashionable model before explaining the professional mechanism.
- Do not invent domain facts, standards, thresholds, or empirical formulas.
- Mark unverifiable professional claims as assumptions or verification needs.
- Do not treat literature or excellent-paper methods as directly transferable.
- Prefer domain-faithful formulas and constraints over generic model templates.
- If a common mathematical model conflicts with the professional background, say so explicitly.

## Supporting Files

- `templates/domain_modeling_baseline_report.md`
- `checklists/domain_fit_modeling_checklist.md`
- `references/training_informed_domain_modeling.md`
