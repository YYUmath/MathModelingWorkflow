# Prior Training Usability Gate

Use this gate before reusing old official-source training outputs in a new framework, mock judging workflow, Skill update, or product design.

## 1. Decision Labels

| Label | Meaning | Allowed use |
|---|---|---|
| `usable_reference` | Evidence is strong enough for training reference. | Case study support, card reference, route example. |
| `usable_with_caution` | Core logic is useful, but confidence limits must be shown. | Limited reference with explicit caveats. |
| `needs_supplement` | Existing output can remain, but missing evidence should be added. | Supplement rather than full retraining. |
| `needs_targeted_retraining` | Affected sections should be redone. | Do not use the weak section until retrained. |
| `do_not_generalize` | Evidence is too weak for broad rules. | No Skill rule, stable pipeline, benchmark, or product rubric. |

## 2. Gate Checklist

| Dimension | Pass condition | Failure impact |
|---|---|---|
| Official problem statement | Official source exists and is readable. | Reduce problem-fit confidence. |
| Excellent paper | Official paper source exists and text is extractable. | Reduce paper-analysis confidence. |
| Attachments/data | Official attachments or templates are checked. | Reduce artifact confidence. |
| Result files | Submitted files or reproducible substitutes are available. | Do not verify numerical tables or template consistency. |
| Code | Runnable source or reliable reconstruction exists. | Do not claim code reproducibility. |
| OCR quality | Formulas, tables, and code are image-checked when needed. | Treat exact formulas and code as uncertain. |
| Official guidance | Guidance is separated from paper author choices. | Do not infer organizer intent. |
| Model interface | Inputs and outputs are explicit across stages. | Do not use as a pipeline exemplar. |
| Knowledge cards | Cards are indexed and evidence source is clear. | Do not use in routing views yet. |
| Pipeline maturity | `evidence_count` and `maturity` are recorded. | Keep as candidate. |

## 3. Required Output Table

| Training result | Decision label | Allowed use | Forbidden use | Supplement or retraining action |
|---|---|---|---|---|
|  |  |  |  |  |

## 4. Retraining Policy

Prefer targeted supplement over full retraining when:

1. official source metadata is sound;
2. the case study structure is complete;
3. the weak point is artifact verification, OCR formula checking, or code reproduction.

Use targeted retraining when:

1. the paper may not satisfy an official requirement;
2. model-interface logic is unclear;
3. official guidance conflicts with the paper route and the conflict was not recorded;
4. a previous output is about to be used as a mock-judging rubric or Skill update.

Use full retraining only when:

1. the official problem statement or paper source was wrong;
2. the case study skipped required comparison with the original problem;
3. the output is a legacy single-paper note rather than a full-problem case study;
4. evidence boundaries are missing.
