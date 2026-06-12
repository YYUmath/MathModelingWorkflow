# Training-Informed Competition Use

## Purpose

Use this reference when an optimization model drives final decisions, schedules, routing, resource allocation, or official result templates.

## Competition Checkpoints

| Checkpoint | Required Question |
|---|---|
| Decision variables | What exactly can be chosen by the team/model? |
| Objective fit | Does the objective match the official deliverable and real decision goal? |
| Constraint completeness | Are capacity, balance, exclusivity, continuity, time, policy, and domain constraints represented? |
| Upstream parameters | Which earlier estimates, classifications, predictions, or scenarios become coefficients or constraints? |
| Algorithm choice | Can an exact LP/MILP/NLP baseline solve the problem, or is a heuristic justified by scale/nonlinearity? |
| Output audit | Does the solution satisfy result templates, feasibility checks, and real-world bounds? |

## Training Lessons

- CUMCM 2024 C crop planning training shows the value of workbook-to-optimization-to-template audits: parsing official attachments, building constraints, exporting result workbooks, and checking feasibility are part of the model.
- WZU project review shows optimization outputs must map to paper conclusions, figures, and reproducible artifacts.
- Heuristics such as GA, PSO, DEGA, or NSGA-II can be useful, but should be compared against a small exact baseline or sanity solution when possible.

## Do Not Generalize

- Do not copy crop-planning constraints, sales caps, or objective weights into unrelated problems.
- Do not treat a feasible numerical solution as valid until constraints, units, and template outputs are audited.
- Do not use a heuristic only because an excellent paper used one.
