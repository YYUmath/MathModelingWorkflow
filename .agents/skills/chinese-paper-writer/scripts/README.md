# Chinese Paper Writer Scripts

## Abstract Audit

Use `audit_competition_abstract.py` before submitting a competition abstract for
human review:

```powershell
python .agents/skills/chinese-paper-writer/scripts/audit_competition_abstract.py `
  path/to/abstract.md --questions 3
```

Resolve warnings through paper evidence and human judgment rather than adding
empty keywords mechanically.

## Writing Learning Artifact Audit

Use `audit_writing_learning_artifact.py` to check whether a writing-learning
artifact contains the required structure and guardrails:

```powershell
python .agents/skills/chinese-paper-writer/scripts/audit_writing_learning_artifact.py `
  path/to/section_blueprint.md --artifact-type section-blueprint
```

Supported artifact types are:

- `section-blueprint`
- `writing-anatomy`
- `strategy-card`
- `comparative-review`

The audit rejects missing required sections, missing core table fields,
copy-oriented instructions, and unsupported stable-strategy maturity claims.
It does not establish mathematical correctness, evidence quality, natural
language quality, or human persuasiveness.
