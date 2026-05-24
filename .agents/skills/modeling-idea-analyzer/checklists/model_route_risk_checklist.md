# Model Route Risk Checklist

## Data Risk

- [ ] Required data exists or is defensibly assumed.
- [ ] Assumptions are separated from facts.
- [ ] Missing data has a fallback.

## Model Risk

- [ ] The route does not choose a model before defining outputs.
- [ ] Formulas and variables are explainable.
- [ ] Advanced methods have a reason beyond novelty.

## Interface Risk

- [ ] Outputs from one stage feed later stages.
- [ ] No model is decorative.
- [ ] Subproblem conclusions jointly support the final answer.

## Verification Risk

- [ ] A minimal experiment can be run.
- [ ] Sensitivity or robustness can test key assumptions.
- [ ] Failure criteria are defined.

## Paper Risk

- [ ] The route can be written clearly under competition time limits.
- [ ] Figures and tables can support actual conclusions.
- [ ] Claims do not exceed evidence.
