# Route Comparison Rules

Use this file to compare candidate modeling ideas.

## Comparison Dimensions

| Dimension | What to check |
|---|---|
| Problem fit | Does the route answer official deliverables? |
| Data demand | What data, parameters, and assumptions are required? |
| Feasibility | Can it run within time and tools? |
| Interpretability | Can variables, formulas, and results be explained? |
| Interface clarity | Do stages pass usable outputs forward? |
| Validation plan | Can sensitivity, robustness, or comparison be done? |
| Presentation value | Can the route produce meaningful tables, figures, and conclusions? |
| Risk | What is most likely to fail? |

## Verification Gate

Before promoting a route to `pipeline-pattern-matcher`, define:

1. Minimal input sample.
2. Minimal runnable model or calculation.
3. Expected output format.
4. Evidence that would support keeping the route.
5. Evidence that would force abandoning the route.

## Keep / Revise / Abandon

- Keep: clear deliverable, available data, runnable test, interpretable output.
- Revise: promising route but weak interface, missing validation, or too many assumptions.
- Abandon: unsupported data, decorative model, unverifiable mechanism, or conclusion mismatch.

## Human-in-the-Loop Points

Ask for human choice when:

1. The conservative and innovative routes answer different strategic goals.
2. A route depends on competition-time risk tolerance.
3. External data collection is required.
4. The route changes the paper's story or deliverable priority.
