# CUMCM 2023 B Presentation Note

## Reusable Presentation Patterns

| Pattern | Why useful | Required evidence |
|---|---|---|
| Geometry diagram before formula | Coverage and overlap definitions are visual and easy to misuse. | diagram labels must match variables in formulas |
| Direction-angle table | Q2 has directional symmetry and angle-dependent coverage. | table values plus explanation of angle meaning |
| Line-position plot | Q3/Q4 route output should be visible. | concrete line coordinates and boundary coverage |
| Contour plus route overlay | Shows whether routes follow local bathymetry structure. | contour source and line coordinate source |
| Metric summary table | Final answer needs route length, leakage ratio, and over-20% overlap length. | reproducible audit calculation |

## Abstract-Writing Lesson

For this problem type, a good abstract should not only list Q1-Q4. It should summarize the model chain:

```text
swath geometry -> line-spacing rule -> simple-region route -> complex-grid partition -> actual overlap/leakage audit
```

It should avoid unsupported phrases such as "optimal route" unless route coordinates, audit metrics, and template artifacts are verified.
