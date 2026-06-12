# Model Innovation Balance

## Purpose

Use this reference when the modeling plan risks becoming either too plain or too decorative. The goal is to help a competition team open useful ideas while keeping traceability, feasibility, and paper clarity.

## Core Rule

A good route is not the most complex route and not always the easiest route. It is the route whose mathematical structure best matches the problem essence, whose advantage over alternatives can be explained, and whose risks can be tested in time.

## Three Route Levels

| Level | Role | Good Signal | Reject When |
|---|---|---|---|
| Conservative baseline | Guarantees an answer and anchors comparison | Directly answers all subproblems with clear assumptions | It becomes the only route without considering useful improvements |
| Moderate innovation | Main competition candidate in many problems | Adds one meaningful improvement with manageable implementation risk | The improvement cannot be validated or explained |
| High-risk high-reward | Exploration route or optional enhancement | Could substantially improve insight, robustness, or presentation | It needs unavailable data, opaque tuning, or too much contest time |

## How to Open Ideas Without Forcing Complexity

Start from the modeling essence:

1. What is being predicted, optimized, classified, evaluated, simulated, or explained?
2. Which real-world mechanism or constraint makes the problem nontrivial?
3. What would a baseline route miss?
4. Which single enhancement would most improve validity or paper value?
5. What minimal experiment can test whether the enhancement is worth keeping?

## Innovation Should Improve One of These

| Improvement Type | Example Question | Evidence Needed |
|---|---|---|
| Better problem fit | Does the model reflect the actual decision or mechanism? | Mapping from problem requirement to variable/formula |
| Better comparison | Does it outperform or refine a simpler baseline? | Baseline table, sensitivity result, or scenario comparison |
| Better subproblem chain | Does it make later subproblems depend on earlier results naturally? | Result dependency map or formula-level use |
| Better robustness | Does it expose uncertainty, stability, or risk? | Sensitivity, perturbation, or confidence analysis |
| Better presentation | Does it produce clearer figures, tables, or decision logic? | Figure/table claim-evidence map |

## Misuse Warnings

- Do not present GA, PSO, NSGA-II, LSTM, graph neural networks, or CVaR as innovation by name alone.
- Do not add a high-level model if the input variables are invented or cannot be checked.
- Do not abandon a richer route only because it is less convenient; first define a small feasibility test.
- Do not let reproducibility concerns erase all modeling ambition. Reproducibility is a gate, not the only objective.
