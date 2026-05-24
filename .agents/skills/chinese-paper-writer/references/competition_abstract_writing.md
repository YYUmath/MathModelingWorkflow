# Competition Abstract Writing

Use this reference when drafting or revising the abstract of a Chinese mathematical modeling paper.

## Core Principle

The abstract is a whole-paper distillation written after the main body is complete. It should not read like a plan, a problem-by-problem checklist, or a loose introduction.

The abstract should compress:

1. The real problem and modeling contradiction.
2. The overall model chain.
3. The key results and their conditions.
4. The validation or robustness evidence.
5. The final decision, interpretation, or policy implication.

## Recommended Logic

### Paragraph 1: Problem and Model Chain

State the practical problem, the main modeling contradiction, and the integrated model chain.

Good abstract logic:

- problem object
- hard constraints or key trade-offs
- model system
- inputs and outputs of the whole chain

Avoid:

- background-only openings
- empty phrases such as "具有重要意义"
- listing all subproblems before explaining the model chain

### Model-Chain Abstract Pattern

When the paper's subproblems are strongly connected, the abstract should show how one model module supports the next. This is especially important when an early model generates states, scores, forecasts, or constraints that later subproblems use as feasibility gates or optimization inputs.

Useful logic:

```text
base state/result generator
-> feasibility or validation gate
-> parameter or strategy search
-> extension to a harder path/scenario
-> final speed/capacity/decision conclusion
```

Avoid writing five isolated "针对问题..." sentences when the real strength is the chain between problems. If using a question-by-question surface structure, each sentence should still name the interface: what previous output is reused, what gate is added, and what result is produced.

Source example type: `CUMCM_2024_A` shows a reusable abstract pattern where Q1 provides a position/velocity state generator, Q2 adds collision feasibility, Q3 searches pitch through the feasibility gate, Q4 generalizes the path, and Q5 applies a speed cap. Do not copy wording or case-specific values; transfer only the chain logic.

### Paragraph 2: Main Results

Report only the most important quantitative or decision results. Link results to scenarios, assumptions, or constraints.

Good result logic:

- scenario or object
- result value or ranking
- reason the result matters
- boundary of interpretation

Avoid:

- unsupported "optimal" claims
- too many secondary numbers
- results without conditions

### Paragraph 3: Validation and Conclusion

Summarize sensitivity, robustness, error analysis, comparison, or feasibility evidence. End with the conclusion that the paper can actually support.

Good conclusion logic:

- evidence type
- stability or limitation
- practical implication
- non-overstated final claim

Avoid:

- claiming universal validity from one scenario
- repeating the problem statement
- broad policy claims without model or source support

## Use of External Writing References

`research-paper-writing` can help with paragraph message, reverse outlining, and claim-evidence mapping.

`nature-polishing` can help improve academic expression, but the final style must remain direct, concise, and suitable for Chinese mathematical modeling competitions.

`nature-figure` can inspire figure polish, but the abstract should discuss figures only when the figures support conclusions.

## Official Source Training

When extracting abstract-writing patterns from official materials:

1. Record whether the source is an official excellent paper, official post-contest guidance, official solution note, or judging commentary.
2. Do not copy wording from excellent papers.
3. Extract structure and evidence habits, not phrases.
4. If official guidance emphasizes a writing or modeling mistake, store it as a checklist item or warning before changing `SKILL.md`.

## Claim-Evidence Gate

Before finalizing, map each major abstract claim:

| Claim | Evidence in paper | Status |
|---|---|---|
| Model claim | Formula, model section, algorithm, or route table | supported / weaken |
| Result claim | Table, figure, code output, or computed value | supported / weaken |
| Robustness claim | Sensitivity, robustness, residual, or comparison analysis | supported / weaken |
| Practical claim | Model result plus official source or domain evidence | supported / weaken |
