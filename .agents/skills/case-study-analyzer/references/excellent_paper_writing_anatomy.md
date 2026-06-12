# Excellent-Paper Writing Anatomy

Use this reference when an official excellent paper is available and the case
study should teach writing, not only modeling.

## Core Boundary

Analyze what the writing does and why it works. Do not preserve sentences for
later imitation.

The unit of learning is a rhetorical decision:

```text
reader question
-> writing move
-> evidence used
-> result or transition created
```

The unit of learning is not a polished source-paper sentence.

## Language Source Eligibility

Official excellent-paper status permits analysis, but it does not make every
passage a positive language benchmark. Assign each sampled passage one role:

- `positive_language_benchmark`;
- `structure_only_reference`;
- `negative_language_case`;
- `evidence_chain_case`;
- `excluded`.

Positive language evidence requires official-source verification, page-image
verification, and passage-level language screening. Project and practice
papers cannot count as positive excellent-paper language evidence by default.
Use `chinese-paper-writer/references/language_learning_source_eligibility.md`.

## Five Analysis Levels

### 1. Paper-Level Argument Architecture

Separate the paper's argument architecture from its mathematical pipeline.

Ask:

- What must the reader understand before the first model?
- Where does the paper establish credibility?
- Where are alternatives compared?
- How are later questions shown to extend or use earlier results?
- How does the paper close the argument and limit its conclusions?

### 2. Section Role And Sequence

For every major section, identify:

- the reader question it answers;
- the claim or decision it must establish;
- required inputs from previous sections;
- evidence it introduces;
- the transition it creates.

Do not assume that every model section should use the same sequence. A
mechanism section, optimization section, data-analysis section, and decision
section have different rhetorical jobs.

### 3. Paragraph Roles

Sample representative paragraphs instead of describing every paragraph.

Useful roles include:

- define the task or decision basis;
- expose the main difficulty;
- justify an assumption or model choice;
- derive a mechanism or constraint;
- explain an algorithmic action;
- interpret a figure or table;
- compare alternatives;
- state a result and its implication;
- limit a conclusion;
- connect to the next question.

Each paragraph should normally have one controlling message.

### 4. Sentence-Group Moves

Analyze how several sentences advance one paragraph-level message. Common move
sequences include:

```text
result -> baseline comparison -> explanation -> boundary
```

```text
problem difficulty -> modeling response -> mathematical construction -> later use
```

```text
method choice -> selection reason -> rejected alternative -> evidence need
```

Record when the move works and when it becomes formula narration or a method
list.

### 5. Evidence Placement

For figures, tables, formulas, and algorithms, identify:

- what claim they support;
- why they appear at that point;
- what the text explains before and after them;
- whether the artifact is necessary or decorative.

## OCR And Source Confidence

OCR text may support:

- section-order analysis;
- paragraph-role approximation;
- connector and sentence-group analysis when readable;
- figure/table placement analysis.

OCR text must not support:

- exact phrase imitation;
- punctuation or wording exemplars;
- claims that a sentence is stylistically flawless;
- source-paper numerical reuse without independent evidence.
- positive language evidence without checking the corresponding page image.

## Output Rule

Use `templates/writing_anatomy_section_template.md`. Candidate strategies
should later be processed by `knowledge-card-builder`; a single case should
normally remain candidate evidence.
