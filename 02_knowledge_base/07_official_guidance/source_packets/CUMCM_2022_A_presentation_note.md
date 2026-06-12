# CUMCM 2022 A Presentation Note

## 1. Source

- Source case: `CUMCM_2022_A_case_study`
- Source paper: A001 official excellent paper
- Source guidance: `CUMCM_2022_A_official_guidance_note.md`

## 2. Reusable Presentation Features

| Feature | Why useful | Caution |
|---|---|---|
| Abstract follows the whole model chain | It connects force analysis, ODE solving, optimization, validation, and final parameters. | Numerical claims must be traceable to reproducible code or artifacts. |
| Subproblem sections follow solver-to-optimizer logic | Q1 feeds Q2 and Q3 feeds Q4, making the paper easy to follow. | Do not let repeated solver descriptions become verbose. |
| Validation section exists | Period checks and perturbation analysis improve credibility. | Validation should not be overstated as proof of correctness. |
| Appendix code improves traceability | Readers can see intended implementation structure. | OCR code is not runnable source and should not be copied. |

## 3. Official Guidance Presentation Warnings

The official guidance lists several presentation-related weaknesses:

1. incomplete calculation results;
2. poor result presentation;
3. missing result files or wrong file format;
4. no result analysis;
5. no concrete optimization model.

These warnings should be converted into review checks for future CUMCM mechanism-optimization papers.

## 4. Reusable Abstract Pattern

For mechanism-to-optimization problems, a strong abstract can follow:

```text
problem mechanism
-> dynamic model
-> numerical/analytical solver
-> optimization objective
-> final parameter/result
-> validation evidence
```

Do not list subproblems mechanically without explaining how the model chain works.

## 5. What Should Not Be Generalized

- Do not reuse A001's exact wording.
- Do not copy its reported optimum values without reproduction.
- Do not present a genetic algorithm as necessary unless the objective structure justifies it.
