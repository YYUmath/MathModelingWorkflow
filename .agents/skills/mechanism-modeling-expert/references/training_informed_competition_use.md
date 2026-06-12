# Training-Informed Competition Use

## Purpose

Use this reference when physical, biological, ecological, economic, engineering, or policy mechanisms can improve model validity and explanation.

## Competition Checkpoints

| Checkpoint | Required Question |
|---|---|
| Mechanism need | What real-world mechanism cannot be captured by a simple empirical model? |
| Variables | What state variables, parameters, and controls have clear meanings and units? |
| Equation terms | Can each term be explained from a domain relationship or assumption? |
| Parameter source | Are parameters measured, estimated, calibrated, or assumed? |
| Downstream use | Will mechanism outputs feed prediction, optimization, validation, or final conclusions? |
| Validation | Are units, limiting cases, sensitivity, or professional expectations checked? |

## Training Lessons

- CUMCM 2022 A training shows that ODE/dynamic models require solver checks, parameter sensitivity, period/window choices, and power/objective consistency before optimization.
- Domain-knowledge cards show mechanisms should constrain or explain the model, not decorate it.
- A moderate innovation can be a mechanism correction, dimension check, conservation constraint, or mechanism-to-optimization bridge.

## Do Not Generalize

- Do not invent mechanisms that are not supported by the problem or background research.
- Do not use differential equations or dynamic systems when their terms cannot be explained.
- Do not claim causality without evidence.
