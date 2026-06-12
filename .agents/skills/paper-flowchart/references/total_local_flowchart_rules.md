# Total + Local Flowchart Rules

Use this reference after the manuscript logic graph and topology are drafted.

## Purpose

The total flowchart provides the paper route. Local-detail diagrams repair the weaknesses that appeared in multiple excellent-paper tests:

- total chart is too outline-like;
- formula and variable detail disappears;
- geometry or path-planning logic is invisible;
- algorithms become unexplained acronyms;
- model interfaces are unclear.

## Required Decision

First decide the total-chart purpose:

| Total-chart level | Use when | Layout rule |
|---|---|---|
| quick sketch | user only needs an early draft or issue diagnosis | `templates/question-block-total-flow.drawio` |
| final-paper synopsis | user wants a figure aligned with the final paper body | custom draw.io built from the evidence-backed topology |
| modeling-density audit | user needs to inspect variables, formulas, constraints, solver, output, and interface detail | `templates/question-block-panel-flow.drawio` |

Then classify each question block's local-detail need:

| Local need | Use when | Template |
|---|---|---|
| none | target, model, solver, and output are clear in 4-6 total-chart nodes | no local chart |
| geometry/formula | angle, distance, coverage, coordinate, physical relation, or formula derivation is central | `templates/local-geometry-formula-panel.drawio` |
| model interface | prediction/evaluation/feature model feeds optimization, selection, or downstream constraints | `templates/local-model-interface-panel.drawio` |
| algorithm detail | iterative search, evolutionary algorithm, dynamic programming, Bayesian update, simulation, or uncertainty propagation is central | `templates/local-algorithm-panel.drawio` |

## Local Diagram Content

Every local diagram should show:

1. local input from the total chart;
2. variables or states;
3. objective, formula, recurrence, or metric;
4. constraints or feasibility checks;
5. solver, iteration, or calculation step;
6. output returned to the total chart.

## Modeling-Density Audit Granularity

The panel template is an audit/support tool. It may expose:

- target: the mathematical or decision objective of the question;
- input: data, inherited result, parameter, or scenario;
- variables: decision, state, prediction, evaluation, or risk variables;
- model/formula: objective function, core formula, recurrence, score, risk measure, or statistical test;
- constraints: named constraint groups, not generic feasibility text;
- solution: solver plus its input and output;
- output: table, figure, result file, indicator, or final scheme;
- interface: how this output is reused downstream.

Do not force these slots into the final-paper synopsis. They are an internal completeness audit, not the formal figure grammar.

## Minimum Standard

- A total-chart node with only `LSTM`, `PSO`, `NSGA-II`, `DEGA`, `CVaR`, `Spearman`, `动态规划`, or `贝叶斯` is insufficient.
- A local diagram is not a second total chart. It must explain the hidden mathematical interface or calculation.
- Formal diagrams still cannot contain internal audit labels such as `待核验`; uncertainty belongs in the outline.
- Do not deliver a template that is only a decorative chain of rounded rectangles when the user asks for an excellent-paper bottom draft.

## Recommended Output Package

For excellent-paper comparison or final-paper work, deliver at least:

- `final-flow-outline.md`
- a paper-specific total `*.drawio` built from the selected topology
- one or more `local-*.drawio` files when triggers fire
- `comparison_report.md` or `flowchart_audit.md`

For quick drafts, the local-detail diagrams may be listed as required next work, but the report must say the figure is only a底稿.
