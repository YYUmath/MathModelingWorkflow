# Competition Paper Structure And Paragraph Moves

Use this reference after the model, results, and evidence package exist. It
helps convert a technically correct solution into a readable competition
paper without forcing all sections into one template.

## Start With The Reader Question

Every major section should answer one main reader question.

| Section type | Main reader question |
|---|---|
| problem analysis | What makes this question difficult, and what must the model accomplish? |
| mechanism model | How do real-world relations become variables and equations? |
| optimization model | What is decided, under which constraints, and by what criterion? |
| classification or data analysis | How are patterns defined, tested, and used later? |
| algorithm and solution | Why can this procedure solve the formulated model? |
| results and analysis | What was obtained, what evidence supports it, and what does it mean? |
| validation or sensitivity | Which conclusions remain credible under checks or perturbations? |

If a section tries to answer several unrelated reader questions, split it.

## Recommended Section Move Sequences

These are retrieval candidates, not mandatory fixed templates.

### Mechanism Model

```text
physical object and boundary
-> force, flow, state, or conservation relation
-> assumptions and variable definitions
-> governing equation
-> parameter source
-> solvability or validation
-> output used later
```

### Optimization Model

```text
decision context
-> decision variables
-> constraint families and their meanings
-> objective and indicator definition
-> consolidated formulation
-> model type and computational difficulty
-> solver choice and feasibility check
```

### Data Analysis Or Classification

```text
data meaning and quality issue
-> preprocessing rationale
-> pattern or feature definition
-> method selection reason
-> result and diagnostic evidence
-> downstream modeling use
```

### Results And Decision

```text
decision or result headline
-> table or figure evidence
-> baseline, scenario, or alternative comparison
-> explanation of the observed difference
-> feasibility or sanity check
-> conclusion with boundary
```

## Paragraph Role Rules

A paragraph should normally have:

1. one controlling message;
2. evidence, derivation, explanation, or comparison supporting that message;
3. a clear relation to the previous paragraph;
4. a transition or conclusion that makes the next step natural.

Useful paragraph-role sequences include:

```text
motivation -> construction -> solution -> interpretation
```

```text
result -> comparison -> explanation -> boundary
```

```text
limitation -> improvement -> added cost -> use condition
```

Do not create a paragraph solely because several formulas or figures happen to
be adjacent.

## Reverse-Outline Test

After drafting:

1. write one sentence describing each paragraph's actual message;
2. remove formulas, figure numbers, and method names from that sentence;
3. check whether the remaining messages form a coherent argument;
4. merge, split, reorder, or delete paragraphs that do not.

If the reverse outline reads like a list of tools, the section still lacks an
argument.
