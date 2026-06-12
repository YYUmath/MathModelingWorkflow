# Route Comparison Rules

Use this file to compare candidate modeling ideas.

The comparison is meant to open modeling thinking, not to force every problem into the safest route. A competition route should explain why a model fits the question, why it is better than plausible alternatives, how it connects with adjacent subproblems, and what level of innovation it contributes to the paper.

## Comparison Dimensions

| Dimension | What to check |
|---|---|
| Problem fit | Does the route answer official deliverables? |
| Model choice rationale | Why does this model match the mathematical essence of the subproblem? |
| Horizontal advantage | Why is this route better than a simpler, similar, or fashionable alternative? |
| Innovation value | Does the route improve problem fit, feature design, mechanism expression, uncertainty handling, decision value, validation, or presentation? |
| Data demand | What data, parameters, and assumptions are required? |
| Feasibility | Can it run within time and tools? |
| Interpretability | Can variables, formulas, and results be explained? |
| Question-chain fit | Do earlier results support later subproblems or the final decision? |
| Validation plan | Can sensitivity, robustness, or comparison be done? |
| Presentation value | Can the route produce meaningful tables, figures, and conclusions? |
| Risk | What is most likely to fail? |

## Innovation Balance Rule

Do not treat the conservative route as the automatic winner. Keep at least three route levels visible until feasibility evidence or time constraints force a selection:

1. Conservative route: strong baseline, reliable outputs, clear paper explanation.
2. Moderate innovation route: adds one meaningful improvement, such as mechanism correction, uncertainty treatment, scenario expansion, multi-objective tradeoff, or stronger validation.
3. High-risk high-reward route: could materially improve the paper if the data and code support it, but must have a fallback.

Prefer a moderate innovation route when it preserves problem fit, can be tested quickly, and gives the paper a clearer contribution than a baseline method. Reject a high-risk route when its novelty depends on unverifiable data, opaque tuning, or unsupported performance claims.

## Acceptable Innovation Sources

| Innovation Source | Useful When | Audit Question |
|---|---|---|
| Problem reformulation | The original question has an implicit decision, mechanism, or constraint not captured by a naive model | Does the reformulation still answer the official deliverable? |
| Feature or indicator design | Raw variables do not express the modeling essence | Are the features interpretable and traceable to data? |
| Mechanism enhancement | Domain relationships or conservation constraints matter | Does the mechanism reduce unrealistic behavior? |
| Uncertainty handling | Parameters, forecasts, or decisions are sensitive | Does the uncertainty analysis change or justify the decision? |
| Multi-objective or tradeoff design | The problem asks for competing goals | Are tradeoffs shown instead of hidden in arbitrary weights? |
| Validation and sensitivity design | Several routes produce similar results | Does the validation reveal robustness or limits? |
| Figure/table evidence design | The paper needs to persuade through structure | Does the visualization support a concrete conclusion? |

## Verification Gate

Before promoting a route to `pipeline-pattern-matcher`, define:

1. Minimal input sample.
2. Minimal runnable model or calculation.
3. Expected output format.
4. Evidence that would support keeping the route.
5. Evidence that would force abandoning the route.

## Keep / Revise / Abandon

- Keep: clear deliverable, available data, runnable test, interpretable output.
- Revise: promising route but weak interface, missing validation, or too many assumptions.
- Abandon: unsupported data, decorative model, unverifiable mechanism, or conclusion mismatch.

When reporting route comparison to a human team, use modeling-facing language first: model choice reason, comparative advantage, question-chain fit, and innovation level. Keep interface and reproducibility checks as internal audit evidence unless the paper needs to explain a specific parameter transfer or result dependency.

## Human-in-the-Loop Points

Ask for human choice when:

1. The conservative and innovative routes answer different strategic goals.
2. A route depends on competition-time risk tolerance.
3. External data collection is required.
4. The route changes the paper's story or deliverable priority.
