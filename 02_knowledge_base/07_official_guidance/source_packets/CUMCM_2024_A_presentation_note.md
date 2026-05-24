# CUMCM 2024 A Presentation Note

## Reusable Presentation Patterns

| Pattern | Evidence | Reusable part | Risk |
|---|---|---|---|
| Abstract as model-chain distillation | A163 abstract | Presents Q1 as base state model, Q2/Q3 as feasibility extensions, Q4 as path generalization, and Q5 as speed-cap extension | Can become a mechanical question-by-question list if final conclusions are missing. |
| Problem analysis before formulas | A163 section 2 | Explains why each question depends on earlier modules | Must not over-explain background at the expense of model precision. |
| Figures for geometric meaning | A163 Q2/Q3/Q4 figures | Uses path, collision, and turning diagrams to make formulas readable | Figures must support a specific claim, not decorate. |
| Selected result tables | Official problem statement and A163 tables | Reports required representative times/handles in the paper body | Must still generate full result files. |
| Appendix code list | A163 appendix | Signals traceability between model and implementation | Image-only/OCR code is not enough for reproducibility. |

## Abstract Training Lesson

For a multi-question chain like 2024 A, a strong abstract should not simply say "for question one... for question two..." in isolation. It should show:

```text
base state generator
-> collision/feasibility boundary
-> parameter search
-> path generalization
-> speed cap conclusion
```

The A163 abstract is useful because each paragraph names the model role and its connection to later work. Its weakness is that numerical headline results are not emphasized early enough for a final competition abstract.

## What Should Be Stored In Skills Later

- `chinese-paper-writer`: after more cases, strengthen the abstract template's "model-chain plus headline-result" requirement.
- `visualization-designer`: after more cases, add a geometry-problem figure pattern for path, collision, and transition diagrams.
- `model-interface-auditor`: after more cases, add a check that later subproblems call earlier state generators rather than merely citing them.

No skill file should be modified from this single case alone.
