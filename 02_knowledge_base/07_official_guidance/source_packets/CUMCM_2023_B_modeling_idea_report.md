# CUMCM 2023 B Modeling Idea Report

## Modeling Essence

Multibeam survey-line design is a geometric coverage problem with an optimization layer. The key modeling object is the interface between local seabed geometry, swath width, adjacent-line overlap, and route metrics.

## Candidate Routes

| Route | Description | Data demand | Feasibility | Interpretability | Presentation value | Main risk |
|---|---|---|---|---|---|---|
| Conservative | Derive Q1/Q2 formulas, use parallel lines for Q3, split Q4 by contours and fit local planes as in official guidance | official grid and templates | high | high | high | may not minimize length aggressively |
| Moderate innovation | Add local interpolation and adaptive subregion sizing, then audit actual overlap on dense grid | official grid, interpolator | medium-high | medium-high | high | partition choices need justification |
| High-risk high-reward | Curved or nonparallel lines with custom overlap definition and continuous optimization | dense surface model | medium-low | medium | high if successful | difficult overlap definition and solver risk |
| B477 author route | Interpolation/random forest plus modified moth-flame search after regional splitting | official grid plus code | medium-low | medium-low | medium-high | black-box route cannot be verified from OCR alone |

## Recommended Route

Use the conservative-to-moderate route:

```text
Q1/Q2 geometry
-> Q3 parallel-line spacing with direction proof
-> Q4 contour-based partition
-> local plane fitting and line generation
-> actual overlap/leakage audit on original/interpolated grid
```

## Routes To Avoid

- Do not start with a swarm/intelligent optimizer before defining coverage width, overlap, line coordinates, and audit metrics.
- Do not use fixed north-south or east-west lines in Q4 unless local contour/normal evidence supports it.
- Do not claim a curved route is better unless two-line curved overlap is explicitly defined and computable.

## Minimum Feasibility Tests

1. Reproduce Q1/Q2 formula values for a small number of positions.
2. Generate Q3 line coordinates and check boundary coverage and 10%-20% overlap.
3. Fit one local plane from the Q4 grid and verify its slope/normal direction.
4. Compute leakage and over-20% overlap on a small grid patch.
