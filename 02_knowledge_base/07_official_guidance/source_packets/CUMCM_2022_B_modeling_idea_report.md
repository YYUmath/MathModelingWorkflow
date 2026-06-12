# CUMCM 2022 B Modeling Idea Report

## 1. Modeling Essence

This problem is a bearing-only geometric localization and formation-adjustment task. The core is to respect the information constraint: UAVs may use local direction-angle observations, not hidden coordinates, distances, shared receiver information, or simultaneous transmit/receive behavior.

The full route should move from a localization primitive to identity ambiguity resolution, then to signal-constrained adjustment and formation extension.

## 2. Candidate Modeling Ideas

| Route | Core idea | Data demand | Implementation difficulty | Interpretability | Main risk |
|---|---|---|---|---|---|
| Conservative and stable | Derive circle-intersection or sine-theorem localization; enumerate symmetric identity cases; design simple iterative adjustment with explicit signal roles. | official geometry, initial table for Q1(3), generated angle observations | medium | high | Case handling can be verbose. |
| Moderate innovation | Use a unified nonlinear bearing-equation solver with multiple initializations, plus residual and ambiguity checks. | same as above plus solver validation | medium-high | medium-high | Solver may hide geometry assumptions. |
| High-risk high-reward | Use bearing rigidity or distributed optimization for arbitrary formations. | strong geometric proof and many synthetic tests | high | medium | Easy to overbuild and hard to present under contest time. |

## 3. B030 Author Route

B030 follows a conservative-to-moderate geometry route:

```text
sine-theorem localization cases
-> enumeration and simulation
-> one-extra-transmitter conclusion for Q1(2)
-> FY02/FY05/FY08 reference adjustment
-> angle update then radius update
-> cone formation decomposed into circular groups
```

The route is coherent, but several details are paper-specific and not reproduced from runnable code.

## 4. Official Guidance Contrast

The official guidance provides two key anchors:

1. For Q1(1), both polar circle-intersection and sine-theorem localization models are legitimate.
2. For Q1(2), one additional unknown-numbered transmitter is sufficient if angle relations resolve the identity/position ambiguity.
3. For Q1(3), the official route emphasizes standard-angle dynamic adjustment and states that FY00 plus two circle UAV transmitters can support uniform circular adjustment.
4. For Q2, the guidance stresses using the cone formation's own structure, especially six-sector circles and ideal equilateral triangles.

Therefore, future solutions should not simply copy B030's reference choices. They should first audit available information, then choose the geometry route that is easiest to justify and reproduce.

## 5. Models or Routes That Should Not Be Used

1. Coordinate correction that ignores the "angle-only" condition.
2. A localization formula that assumes unknown transmitter identity is known.
3. A multi-UAV adjustment scheme that pools receiver observations.
4. A scheme where transmitting UAVs also receive signals in the same adjustment round.
5. A cone-formation route that mechanically reuses circular formulas without structural justification.
6. A final coordinate table without iteration rules, residuals, or signal-selection records.

## 6. Minimum Feasibility Tests

| Candidate route | Minimum test |
|---|---|
| Conservative | Generate a circular formation, compute receiver-local angle observations, recover positions, and show ambiguity handling on a symmetric case. |
| Moderate | Compare nonlinear solver results with a known geometric special case and report multiple-initialization consistency. |
| High-risk | Demonstrate the distributed or rigidity route on circular and cone formations with information-constraint audits. |

## 7. Recommended Route

Recommended main route for future competition use:

```text
official information audit
-> coordinate convention and formation invariants
-> analytic bearing-only localization primitive
-> ambiguity/identity resolution
-> signal-selection table for each adjustment round
-> iterative update with geometry residuals
-> extension by target-formation invariants
-> validation plots and residual tables
```

Backup route:

```text
angle-observation simulation
-> robust enumeration of candidate positions
-> simple update rule
-> residual-based final check
```

Use high-level distributed optimization only if the team can prove the information interface and explain convergence within the paper.
