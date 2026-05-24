# External Skill Integration Decision Rules

## Default stance

Do not assume imported skills are inferior to local skills. Evaluate their core capability first, then decide the correct integration level.

## Decision levels

| Decision | Use when | Storage |
|---|---|---|
| Adopt as project skill | The skill covers a stable recurring task not adequately covered by current skills | `.agents/skills/<new-name>/SKILL.md` |
| Adopt with guardrails | The workflow is strong but needs repository-specific evidence, compliance, or output-path constraints | New project skill plus references/checklists |
| Merge into existing skill | The capability improves an existing skill but should not create a second trigger point | Existing skill support layer, rarely `SKILL.md` |
| Convert to support layer | The imported content is a method, checklist, template, style guide, or partial workflow | `references/`, `templates/`, `checklists/`, or `scripts/` |
| Keep external only | The skill is useful through an installed plugin but does not need local ownership | No local copy; document boundary if needed |
| Reject or prohibit parallel existence | The skill conflicts with modeling workflow, traceability, compliance, or existing authority | Record reason only |

## Adopt as project skill when all are true

1. The skill handles a recurring repository task.
2. The task is not merely a one-off source case.
3. The workflow has stable inputs and outputs.
4. The skill can be given a clear boundary.
5. It does not override mathematical reasoning, source verification, or final audit.
6. It can be made compliant with live competition restrictions.

## Adopt with guardrails when

1. The external workflow is mature and valuable.
2. The workflow may otherwise overreach into model selection, unsupported claims, or publication.
3. A short set of project-specific rules can make it safe.

Examples of guardrails:

- Do not search live current-year competition discussions.
- Do not treat CI success as model validity.
- Do not publish before reproducibility evidence is recorded.
- Do not let language polishing create unsupported claims.

## Merge into existing skill when

1. The existing skill already owns the trigger.
2. A second project skill would create ambiguous routing.
3. The external content improves references, templates, checklists, or scripts.
4. The imported workflow is only one phase of an existing project workflow.

## Convert to support layer when

1. The content is mainly criteria, examples, command patterns, prompt patterns, or style guidance.
2. It supports but does not own a workflow.
3. It should be loaded only when needed.

Recommended mapping:

- Detailed knowledge -> `references/`
- Repeated output formats -> `templates/`
- Review criteria -> `checklists/`
- Repeatable mechanical operations -> `scripts/`

## Reject or prohibit when

1. It encourages copying excellent papers or external answers.
2. It bypasses official-source verification.
3. It encourages model-first reasoning.
4. It weakens traceability of data, formulas, code outputs, figures, tables, or conclusions.
5. It violates live competition restrictions.
6. It duplicates an existing project skill with no clear boundary.

## Naming rules

Use project-specific, hyphen-case names. Avoid broad names such as `github`, `paper`, `review`, or non-descriptive names such as `yeet` when creating local project skills.

Prefer names that reveal the repository layer:

- `github-collaboration-orchestrator`
- `github-pr-review-handler`
- `github-ci-debugger`
- `git-publish-orchestrator`
- `external-skill-integrator`
