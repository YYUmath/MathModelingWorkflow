# Mechanism-to-Optimization Narrative

Use this reference when a paper first builds a shared mechanism model and then expands it into optimization models across subproblems.

## Narrative Logic

The reader should see this chain:

Problem mechanism -> state variables -> event or evaluation rule -> objective function -> baseline solution -> optimized strategy -> expanded resource strategy -> final conclusion.

Each new subproblem should state what is reused and what is newly added.

## Good Writing Moves

- Explain the physical or real-world mechanism before introducing optimization algorithms.
- Define state variables and event rules once, then reuse them.
- In each subproblem, state the added decision variables and constraints.
- Link the result table back to the official deliverable.
- Discuss limitations of the mechanism assumptions and optimization route.

## Avoid

- Jumping from problem restatement directly to an optimizer.
- Rebuilding unrelated models for each subproblem when a shared mechanism exists.
- Reporting algorithm output without explaining the event or objective it optimizes.
- Claiming global optimality for heuristic or decomposed routes without evidence.
- Copying the source case's domain parameters into unrelated problems.

## Suggested Paragraph Pattern

1. State what the previous model already provides.
2. State what new decision variables or constraints appear in this subproblem.
3. Define the objective in terms of the shared interface.
4. Explain the solution method and why it is appropriate.
5. Present the result and connect it to the official question.
