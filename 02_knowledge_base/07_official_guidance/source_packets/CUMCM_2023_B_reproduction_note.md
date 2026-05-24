# CUMCM 2023 B Reproduction Note

## Available Reproduction Inputs

| Artifact | Status | Use |
|---|---|---|
| `附件.xlsx` | available | Q4 depth grid, coordinates in nautical miles, depth in meters |
| `result1.xlsx` | available official template | Q1 output schema |
| `result2.xlsx` | available official template | Q2 output schema |
| B477 appendix code | OCR only | idea reference, not runnable source |
| B477 submitted result files | unavailable | cannot verify body-template consistency |

## Recommended Reproduction Architecture

```text
load_problem_inputs.py
geometry_swath.py
solve_q1_q2.py
plan_q3_parallel_lines.py
partition_bathymetry.py
fit_local_planes.py
plan_q4_lines.py
audit_coverage_overlap.py
export_result_templates.py
run_all.py
```

## Reproduction Gates

1. Unit conversion gate: nautical miles to meters should be explicit.
2. Formula gate: Q1 and Q2 formulas should be tested on simple flat/symmetric cases.
3. Route-coordinate gate: Q3 and Q4 must output concrete line coordinates, not only plots.
4. Coverage audit gate: compute leakage area ratio and over-threshold overlap length on actual/interpolated grid.
5. Template gate: write and validate `result1.xlsx` and `result2.xlsx` against official row/column structure.

## Current Verification Status

B477's full numerical route is not reproduced. The OCR appendix is useful for tracing the author's workflow, but it should not be treated as executable code. Future reproduction should rebuild from official formulas and official guidance, then compare only high-level metrics with B477.
