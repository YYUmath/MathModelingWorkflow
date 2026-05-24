---
name: external-skill-integrator
description: Use when evaluating external, imported, plugin, GitHub, public-repo, or third-party skills for integration into this mathematical modeling workflow, especially when deciding whether to adopt them as project skills, merge them into existing skills, or demote them to references, templates, or checklists.
---

# External Skill Integrator

Use this skill before integrating external skills, public-agent workflows, plugin skills, or GitHub skills into this repository.

## Core principle

External skills are not demoted by default. First judge whether their core capability can become a stable capability of this repository. Demote only when the external skill would break the mathematical modeling workflow, weaken traceability, or violate live-competition compliance.

## Required inputs

1. External skill name, source path, repository, or plugin source.
2. External skill trigger conditions and workflow.
3. Current project skills that may overlap.
4. Relevant repository rules from `AGENTS.md`.
5. Intended use cases inside mathematical modeling training, competition work, code reproduction, writing, visualization, review, CI, or publication.

If the external skill source is incomplete, mark the decision as provisional.

## Integration decision levels

Use exactly one primary decision for each external skill:

1. Adopt as project skill.
2. Adopt as project skill with guardrails.
3. Merge into an existing project skill.
4. Convert to references/templates/checklists/scripts.
5. Keep external only.
6. Reject or prohibit parallel existence.

## Required evaluation

### 1. Core capability test

Identify the external skill's real capability, not just its name.

Ask:

- Does it handle a stable recurring task in this repository?
- Does it provide a workflow that current project skills do not cover well?
- Can it operate without choosing mathematical models prematurely?
- Can it preserve evidence, artifacts, source metadata, and reproducibility?
- Can it respect live competition compliance?

### 2. Compatibility test

Check conflicts with:

- mathematical modeling stage order
- official-source verification rules
- evidence traceability
- code reproducibility
- figure and table reproducibility
- Chinese mathematical modeling paper style
- AI usage disclosure
- Git submission boundary rules
- live competition restrictions

### 3. Boundary test

Classify the external skill's relationship with existing skills:

- same scope
- upstream helper
- downstream helper
- cross-cutting workflow
- engineering collaboration layer
- language or presentation supplement
- incompatible duplicate

### 4. Migration design

For every accepted or partially accepted skill, specify:

1. Target project skill name or target existing skill.
2. What to preserve unchanged.
3. What to modify for this repository.
4. What to remove.
5. What must move to `references/`, `templates/`, `checklists/`, or `scripts/`.
6. Trigger conditions after integration.
7. Call order relative to the mathematical modeling workflow.

## Required output

### Conflict table

| External skill | Overlap | Conflict type | Severity | Resolution |
|---|---|---|---|---|

### Decision matrix

| External skill | Core capability | Decision | Target location | Guardrails | Reason |
|---|---|---|---|---|---|

### Migration matrix

| Source | Preserve | Modify | Move to support layer | Drop | Target file |
|---|---|---|---|---|---|

### Unified call order

State where the integrated skill appears in:

1. official-source training workflow
2. actual competition workflow
3. code reproduction workflow
4. review, CI, GitHub, or publication workflow

### Proposed file changes

List exact files to add or modify.

## Project-specific rules

- Do not create a new project skill only because one external skill is attractive.
- Do not force external workflows into the modeling core if they belong to collaboration, publication, writing, or presentation layers.
- Do not keep two project skills with the same trigger and authority.
- If an external skill is adopted as a project skill, rename it when the original name is too broad, non-domain-specific, or likely to conflict.
- Keep `SKILL.md` concise. Put detailed imported knowledge into support files.
- Preserve source attribution when importing from public repositories or plugin skills.
- Use `skill-evolution-manager` after the integration proposal to decide whether related knowledge cards, pipeline patterns, skill support files, or logs should be updated.

## Supporting files

Use these when drafting integration outputs:

- `references/integration_decision_rules.md`
- `templates/external_skill_integration_matrix.md`
- `checklists/external_skill_compatibility_checklist.md`
