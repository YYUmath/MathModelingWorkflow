# Internal Interface Audit Boundary

## Purpose

Use this reference to keep model-interface auditing in the correct role. Interface checks are backend quality control for mathematical modeling work. They prevent parameter handoff errors, disconnected subproblems, and unsupported conclusions, but they should not dominate the modeling idea stage or the paper narrative.

## Correct Role

Interface auditing should answer:

- Does an earlier model produce a quantity that the later model actually uses?
- Are the units, scales, sample scope, time horizon, and assumptions consistent?
- Does the conclusion from one subproblem support the next subproblem or final recommendation?
- Is any model decorative, duplicated, or disconnected?

## Competition-Facing Translation

| Backend Audit Term | Paper-Friendly Expression |
|---|---|
| Data interface | Data source, variable definition, sample scope |
| Model interface | Parameter transfer, constraint coefficient, scenario grouping, initial condition |
| Result interface | Result use, comparison basis, decision input |
| Conclusion interface | Evidence chain, conclusion support, final recommendation basis |

## Boundary Rule

Do not ask a team to design a solution by starting from "interfaces." Start from problem essence, model choice, route comparison, and innovation value. Use interface audit after candidate routes exist, and translate failures into modeling issues such as:

- "the optimization model uses no result from the prediction model"
- "the classification labels do not affect later decisions"
- "the parameter estimated in question 1 has a different unit or time horizon in question 2"
- "the final recommendation is not supported by the validation result"
