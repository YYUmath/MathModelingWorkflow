# Competition Chinese Rhetorical Moves

This reference stores functional Chinese writing moves. It is not a phrase
bank and must not be used to manufacture polished but unsupported prose.

## Move Design

For each move, determine:

```text
rhetorical job
-> evidence available
-> sentence-group sequence
-> conclusion boundary
```

## Common Moves

### Define The Modeling Difficulty

Use when the reader must understand why a direct calculation or generic model
is insufficient.

```text
state the decision or phenomenon
-> identify the blocking difficulty
-> explain its mathematical consequence
-> state the modeling response
```

Weak use: describing the problem as "complex" without naming the difficulty.

### Justify Model Choice

```text
state the required capability
-> explain why the selected model provides it
-> compare one plausible alternative
-> state the remaining limitation or evidence need
```

Weak use: listing model advantages unrelated to the current task.

### Introduce Assumptions

```text
identify the unavailable or negligible mechanism
-> state the simplifying assumption
-> explain the gained tractability
-> state the risk if the assumption fails
```

Weak use: declaring assumptions without explaining their effect.

### Explain Formula Or Constraint

```text
state the real-world meaning
-> define the mathematical relation
-> explain key terms or coupling
-> state how it affects feasibility, solution, or later use
```

Weak use: paraphrasing symbols line by line after the formula.

### Explain Algorithmic Action

```text
state the computational obstacle
-> explain the algorithmic action that addresses it
-> state stopping, selection, or feasibility logic
-> connect the output to the paper result
```

Weak use: naming an algorithm without explaining what it does in this model.

### Interpret A Figure Or Table

```text
state what should be noticed
-> cite the relevant comparison or trend
-> explain why it occurs
-> state the conclusion and boundary
```

Weak use: repeating every number in the table or saying only "as shown".

### Report A Result

```text
state the result
-> compare against a baseline, scenario, or requirement
-> explain its modeling or decision meaning
-> state applicable conditions
```

Weak use: closing with "the result is good" or an unsupported universal claim.

### Connect Questions

```text
name the previous output used
-> explain the transformation or extension
-> state the new question answered
-> identify the output passed onward
```

Weak use: saying "based on the previous question" without naming the reused
result.

## Language Control

- Prefer concrete modeling verbs such as `定义`, `构造`, `推导`, `比较`,
  `检验`, `识别`, `约束`, and `解释` when they describe real actions.
- Use connectors only when they expose actual progression.
- Replace empty evaluation adjectives with metrics, comparisons, feasibility
  evidence, or explicit boundaries.
- Keep terminology stable across questions.
- Use sentence length and parallel structure to improve readability, but do
  not sacrifice necessary mathematical precision.
