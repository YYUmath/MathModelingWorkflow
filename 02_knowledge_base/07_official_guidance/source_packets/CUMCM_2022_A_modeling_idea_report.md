# CUMCM 2022 A Modeling Idea Report

## 1. Modeling Essence

This problem is a mechanism-based dynamic response and parameter optimization task. The core is to derive floater-oscillator motion equations under wave excitation, compute dynamic states, then optimize damping coefficients by average PTO output power.

## 2. Candidate Modeling Ideas

| Route | Core idea | Data demand | Implementation difficulty | Interpretability | Main risk |
|---|---|---|---|---|---|
| Conservative and stable | Build heave ODE first, verify linear damping using analytical or deterministic baseline, then extend to optimization. | official parameter tables and result templates | medium | high | May require careful formula derivation. |
| Moderate innovation | Use verified ODE solver/RK4 for heave and heave-pitch, then use grid/refinement or deterministic optimizer for damping parameters. | same as above plus template export | medium-high | medium-high | Solver step size and stable-window choice affect optimum. |
| High-risk high-reward | Full coupled nonlinear heave-pitch dynamics plus global heuristic search over damping parameters. | complete parameter audit and robust code | high | medium | Heuristic search can hide modeling or implementation errors. |

## 3. A001 Author Route

A001 follows the moderate-to-high route:

```text
Newton-law modeling
-> RK4 simulation
-> trapezoidal average-power approximation
-> genetic algorithm search
-> period and perturbation checks
```

This route is coherent, but numerical optimum values are not independently reproduced.

## 4. Official Guidance Contrast

The official guidance explicitly includes theoretical treatment for the linear-damping heave model and lists common review problems such as incomplete models, unclear calculation methods, missing result files, lack of theoretical analysis, no concrete optimization model, and many errors in heave-pitch modeling.

Therefore, future solutions should not copy A001's genetic algorithm route blindly. They should first derive the objective, check the linear case, and provide artifact-level outputs.

## 5. Models or Routes That Should Not Be Used

1. Direct genetic algorithm search without deriving the average-power objective.
2. Time-series simulation that does not feed the optimization objective.
3. Heave-pitch equations copied from OCR code without coordinate and inertia verification.
4. Paper-only tables without official workbook export.

## 6. Minimum Feasibility Tests

| Candidate route | Minimum test |
|---|---|
| Conservative | Reproduce linear heave response and average-power curve for a small damping grid. |
| Moderate | Compare RK4 with a library ODE solver on Q1; export one official template-compatible table. |
| High-risk | Verify coupled heave-pitch equations on simplified cases before running global search. |

## 7. Recommended Route

Recommended main route for future competition use:

```text
official parameter audit
-> mechanism ODE derivation
-> deterministic solver verification
-> average-power objective
-> low-dimensional deterministic or hybrid optimization
-> official template export
-> sensitivity and sanity checks
```

Backup route:

```text
RK4 simulation
-> coarse grid search
-> local refinement
-> artifact export
```

Use global heuristic search only after a baseline confirms objective behavior.
