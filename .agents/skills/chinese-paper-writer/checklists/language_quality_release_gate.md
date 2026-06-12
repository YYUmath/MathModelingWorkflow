# Language Quality Release Gate

Use this checklist after structural revision and before accepting a major
section into the full paper.

## Source Boundary

- [ ] Every positive language reference has a passed source-eligibility record.
- [ ] Official excellent papers were screened at passage level rather than
  treated as uniformly excellent prose.
- [ ] Project and practice papers were used only as negative, evidence-chain,
  or revision-test cases.
- [ ] `WZU2026_A_EV_Battery` was not counted as positive language evidence.

## Draft Quality

- [ ] The paragraph sequence answers the section's reader question.
- [ ] Formula and algorithm explanations state purpose, action, and result use.
- [ ] Results are interpreted, compared, and bounded.
- [ ] Unsupported praise and vague evaluation have been removed.
- [ ] Formal prose contains no internal workflow or audit language.

## Paired Review

- [ ] Baseline and enhanced drafts use the same fact and evidence packet.
- [ ] Draft labels were anonymized before human scoring.
- [ ] All eight rubric dimensions were scored.
- [ ] No hard fail remains.
- [ ] Enhanced total is at least 26/32.
- [ ] Enhanced draft improves by at least 4 points.
- [ ] Evidence interpretation and boundary control score at least 3.
- [ ] Human review accepted the section.

## Mechanical Audit

```text
python scripts/audit_writing_learning_artifact.py <source-record.md> --artifact-type source-eligibility
python scripts/audit_writing_learning_artifact.py <review-packet.md> --artifact-type blind-language-review
```

Mechanical audit does not replace human judgment of naturalness,
persuasiveness, or mathematical correctness.
