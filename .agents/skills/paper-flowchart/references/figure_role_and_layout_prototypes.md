# Figure Role And Layout Prototypes

Use this reference after building the evidence-backed logic graph and before selecting a draw.io layout.

## First Gate: What Reading Task Must The Figure Perform?

| Figure role | Use when the reader must understand | Required content | Reject when |
|---|---|---|---|
| whole-paper synopsis | the paper's main model evolution, decisive evidence, and final conclusion chain | core model changes, real cross-question relations, decisive comparison or validation | it becomes a miniature table of contents |
| question structure | one question's inputs, new mathematical relation, model, solution, and evidence | only the current question's distinctive logic and inherited inputs | it repeats the whole paper or copies the same slots for every question |
| model-interface system | how several models exchange variables, candidate sets, parameters, or results | named transfers, model roles, final decision owner | arrows connect only model acronyms |
| algorithm loop | initialization, decision, update, repetition, and termination | real state changes and real loop conditions | the process is only a short linear list |
| geometry/formula derivation | spatial relation or formula construction that text cannot explain quickly | geometry entities, formula dependencies, feasibility relation | it is only prose placed in boxes |
| non-flow alternative | a simple sequence, parameter specification, or comparison | numbered steps, parameter table, route table, or matrix | a flowchart would add no relational meaning |

One paper may require several figure roles. Do not force them into one crowded total chart.

## Second Gate: Which Layout Prototype Matches The Real Topology?

These are layout prototypes, not content templates.

| Prototype | Use when | Visual skeleton |
|---|---|---|
| `linear-model-workflow` | every stage truly consumes the previous output | one clear vertical or horizontal spine |
| `branch-merge-evidence` | parallel evidence or analyses jointly establish one model/result | balanced branches with one visible merge |
| `baseline-with-extensions` | later questions reuse a base model and add risk, constraints, scenarios, or parameters | strong base-model spine with labeled extension branches |
| `model-interface-system` | multiple models exchange explicit variables or candidate sets | left-to-right subsystem groups with labeled transfers |
| `scenario-comparison-matrix` | alternatives or scenarios are solved independently and compared | aligned lanes or matrix ending in a comparison |
| `algorithm-loop` | iteration, judgment, state update, or stopping condition is central | compact orthogonal loop with a visible return path |
| `mixed-paper-synopsis` | the paper contains several of the above | custom composition with one dominant reading path |

## Selection Rules

1. Select the figure role before the layout prototype.
2. Select the prototype from the evidence-backed graph, not from question count or model type.
3. Treat problem-number containers as optional orientation devices.
4. If a later question only extends a previous model, prefer `baseline-with-extensions` over duplicated question panels.
5. If multiple model names appear, require a model-interface table before selecting `model-interface-system`.
6. If a loop has no named state update or stopping rule, reject `algorithm-loop`.
7. If a simple numbered list or table scans faster, use the non-flow alternative.

## Role-Specific Compression

### Whole-Paper Synopsis

- Keep the dominant spine to roughly 5-9 high-signal nodes.
- Show what is inherited, what changes, and what evidence decides the conclusion.
- Move internal formulas and solver iterations to local diagrams.

### Question Structure

- Emphasize the relation newly introduced in this question.
- Show inherited inputs without redrawing the inherited model in full.
- End with a named output, evidence, or downstream use.

### Model-Interface System

- Label transfers with variables or artifacts, not only verbs.
- Distinguish predictive/evaluative outputs from optimization decision variables.
- Make the model that owns the final decision visually clear.

### Algorithm Loop

- Use decision diamonds only for real decisions.
- Use return edges only for real repeated computation.
- Keep the main loop compact; move parameter explanations to a table or note.

## Rejection Gates

Reject or redraw when:

- the same layout could fit an unrelated paper after label substitution;
- a whole-paper synopsis is only a row of problem-number boxes;
- a question structure figure repeats the same five slots used by every question;
- a model-interface figure does not name what is transferred;
- an algorithm loop contains decorative feedback;
- a flowchart is used where a step list or table is clearer.
