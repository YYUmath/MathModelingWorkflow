# Paper Synopsis Content Rules

Use this reference to decide what enters the final-paper flowchart after the manuscript logic graph is established.

## Definition

The flowchart is a compressed visual representation of the paper's models, evidence, results, and conclusions. It is not an early route, a model inventory, or a paragraph summary placed into boxes.

## Source Of Truth

Match the final or near-final body:

- actual models, formulas, constraints, and algorithms;
- actual result tables, figures, metrics, strategies, and comparisons;
- actual validation and sensitivity analysis;
- actual question-to-question use and conclusion support.

If the paper is incomplete, call the output a route draft.

## Internal Audit Roles

For each major section, internally check:

1. what it solves;
2. what mathematical argument it uses;
3. what result or evidence it obtains;
4. what conclusion or downstream use follows.

These roles belong in the outline and audit. Do not automatically turn them into four formal nodes or prefix nodes with their role names.

## Compression Rules

- Keep the model structure that makes the paper distinctive.
- Keep one or two high-signal results when they determine the conclusion.
- Compress routine preprocessing and repeated calculations.
- Move long derivations, algorithm internals, and dense constraints to local diagrams.
- Omit a conclusion block when the result node already states the supported decision.

## Consistency Rules

- Use the same terms and meanings as the body.
- Do not add an attractive method from another paper or official guidance.
- Do not convert weak evidence into a strong conclusion.
- Do not create a downstream dependency absent from the body.
- Record uncertain or rejected content in the outline/report.
