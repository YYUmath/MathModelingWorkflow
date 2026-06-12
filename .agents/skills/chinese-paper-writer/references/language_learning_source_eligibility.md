# Language Learning Source Eligibility

Use this reference before treating any paper, passage, or project draft as
evidence for language-quality learning.

## Core Rule

An official excellent paper is eligible for review, but it is not
automatically a positive language benchmark. Eligibility is decided at the
passage and rhetorical-move level after source verification, page-image
checking, and language-quality screening.

A project or practice paper may support evidence-chain, reproducibility, or
negative-case learning. It must not count as positive excellent-paper language
evidence. Human review may approve a project revision for use in that project,
but it does not convert the project paper into excellent-paper training
evidence.

`04_projects/WZU2026_A_EV_Battery` is an evidence-chain and negative-language
case only. It must not be used as a positive excellent-paper language source.

## Source Roles

| Role | Allowed use | Positive language evidence? |
|---|---|---|
| `positive_language_benchmark` | Learn a verified rhetorical move, sentence-group progression, evidence placement, or boundary decision | yes, only after all gates pass |
| `structure_only_reference` | Learn section order, paragraph roles, or figure/table placement while rejecting weak wording | no |
| `negative_language_case` | Diagnose overclaim, formula narration, method lists, weak transitions, or vague evaluation | no |
| `evidence_chain_case` | Learn claim-to-formula/code/figure/table traceability | no |
| `excluded` | No writing-learning use | no |

One paper may contain passages with different roles.

## Positive Evidence Gate

A passage may be marked `positive_language_benchmark` only when:

1. the source is an official excellent paper;
2. the official source and page image are traceable;
3. the selected passage has been checked against the page image;
4. the passage performs a clear rhetorical job;
5. its language does not rely on unsupported praise, vague comparison, or
   copied problem wording;
6. the reusable unit is recorded as a move or decision, not preserved wording;
7. unsuitable conditions and weak neighboring expressions are recorded.

Use `templates/language_source_eligibility_record.md` and audit it with:

```text
python scripts/audit_writing_learning_artifact.py <record.md> --artifact-type source-eligibility
```

## Project And Practice Boundary

Project and practice papers may reveal real workflow failures that polished
official papers hide. Use them for:

- weak-draft diagnosis;
- evidence-chain repair;
- before/after revision tests;
- reproducibility and claim-traceability checks.

Do not use them to:

- establish excellent-paper wording;
- increase positive language evidence counts;
- justify `stable_reference` language strategies;
- replace official-source comparison.

## Default Decision

When eligibility is uncertain, assign `structure_only_reference` or
`negative_language_case`. Positive evidence requires an explicit pass; it is
never the default.
