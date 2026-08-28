# Problem-Specific Writing Architecture

Use this reference before drafting a question-level paper section. It converts
the active problem, accepted model, evidence, official guidance, and eligible
excellent-paper strategies into a question-specific reading path.

## Source roles

Keep source roles separate:

| Source | What it may control | What it must not control |
|---|---|---|
| Active official problem and attachments | deliverables, variables, constraints, output meaning | missing facts or invented mechanisms |
| Active-year official rules and template | mandatory format and submission constraints | modeling choices not stated by the source |
| Official post-contest guidance or expert commentary | task interpretation, common errors, judging concerns, useful modeling emphasis | unsupported formulas, numbers, or a claim that one route is mandatory when it is not |
| Official excellent paper | candidate section moves, evidence placement, explanation rhythm, figure/table positioning | copied wording, parameters, results, or universal style rules |
| Professional literature and standards | domain mechanisms, parameter meaning, reality checks | current-contest answers or unverified task-specific conclusions |

An event notice, course title, or video description is metadata only. Do not
extract detailed writing rules until the actual article, recording, slides, or
transcript has been reviewed.

## Architecture selection

1. Identify the question's dominant and secondary mathematical tasks.
2. State the reader questions that must be answered in order.
3. Inventory available derivations, code results, figures, tables, comparisons,
   and validation evidence.
4. Extract applicable requirements and common-error warnings from official
   guidance.
5. Retrieve excellent-paper strategies by rhetorical job and evidence type.
6. Reject strategies whose evidence requirements or unsuitable conditions do
   not match.
7. Build the shortest subsection sequence that makes the reasoning complete.

## Candidate sequences by task

These are starting candidates, not fixed templates.

### Mechanism or engineering question

```text
physical object and boundary
-> mechanism decomposition
-> assumptions and variables
-> governing relation derivation
-> parameter source or estimation
-> solution and numerical method
-> residual, conservation, or boundary validation
-> mechanism interpretation and downstream output
```

### Prediction or regression question

```text
prediction target and decision use
-> data meaning and leakage boundary
-> exploratory diagnostics
-> baseline and candidate construction
-> validation design and metric meaning
-> model selection on validation evidence
-> locked final test
-> error structure, uncertainty, and use boundary
```

### Optimization, scheduling, or routing question

```text
decision context and model scope
-> decision variables
-> constraint families with real meanings
-> objective or trade-off construction
-> consolidated formulation
-> model type, coupling, and computational difficulty
-> algorithm choice and detailed solution process
-> feasibility recheck and baseline comparison
-> decision interpretation, sensitivity, and boundary
```

### Evaluation or ranking question

```text
evaluation object and decision purpose
-> indicator construction and source
-> preprocessing and direction rules
-> weighting or aggregation rationale
-> scoring or ranking model
-> discrimination and consistency checks
-> weight or scheme sensitivity
-> decision meaning and non-causal boundary
```

### Classification, clustering, or anomaly question

```text
object and label or grouping meaning
-> feature construction and preprocessing
-> baseline and candidate methods
-> validation, stability, or cluster-quality design
-> selected model and diagnostics
-> group interpretation
-> downstream differentiated decision
-> uncertainty and misuse boundary
```

### Simulation or stochastic question

```text
system boundary and event rules
-> state, agent, queue, or transition definition
-> distribution and parameter evidence
-> simulation algorithm and initialization
-> warm-up, replication, convergence, and randomness control
-> scenario comparison
-> uncertainty and sensitivity
-> decision implication and validity boundary
```

### Hybrid question

Do not concatenate two full templates. Identify the dominant decision chain and
embed the secondary model where its output is consumed. For example, use
`forecast target -> validation -> uncertainty scenarios -> optimization` rather
than writing disconnected prediction and optimization mini-papers.

## Depth test

A reader should be able to answer:

1. Why this mathematical object represents the real question.
2. How each core formula or algorithm step was obtained.
3. Why this candidate was kept over plausible alternatives.
4. How parameters, initial values, stopping rules, and feasibility are handled.
5. Which evidence supports each result and what the result means.
6. Which conclusion is safe, which is conditional, and what is passed onward.

If the section only names methods, narrates formulas, or reports outputs without
these answers, the writing architecture has not passed.
