# Manuscript Logic Topology Rules

Use this reference after selecting the figure role and extracting paper evidence, before choosing any draw.io layout.

## Principle

The formal figure's topology must be inferred from the paper's actual mathematical relations. Section order provides orientation; it does not prove dependency.

## Step 1: Extract Logic Atoms

Record only paper-supported atoms:

| Atom type | Examples |
|---|---|
| input | given data, sampled data, scenario parameters |
| analysis | descriptive statistics, Spearman analysis, mechanism analysis |
| model | objective function, recurrence, risk model, evaluation model |
| constraint | feasibility group, correlation relation, risk bound |
| solver | DEGA, dynamic programming, numerical integration |
| result | optimal strategy, profit, ranking, error, comparison |
| validation | sensitivity, robustness, feasibility, residual test |
| conclusion | decision or claim directly supported by results |

## Step 2: Accept Only Evidence-Backed Edges

An edge is valid only when the paper actually uses the source atom in the target atom.

Valid relations include:

- data or parameter transfer;
- model or formula reuse;
- constraint or scenario extension;
- candidate-set transfer;
- result comparison;
- posterior or uncertainty recomputation;
- validation of a named result;
- result support for a conclusion.

Do not connect nodes merely because they are adjacent sections.

## Step 3: Select Topology

| Topology | Use when | Typical structure |
|---|---|---|
| linear progression | each stage truly consumes the previous stage output | preprocessing -> prediction -> optimization |
| branch and merge | multiple analyses, models, or data sources jointly form one model/result | parallel inputs -> combined model |
| baseline with extensions | later questions reuse a base model and add constraints, risk, scenarios, or correlations | base model -> labeled extensions -> revised models |
| parallel comparison | independent routes or scenarios are compared | route A + route B -> comparison |
| feedback or recomputation | new evidence or uncertainty is fed back into existing models | baseline models + posterior -> rerun |
| hierarchical decomposition | a whole problem splits into levels, components, or states | system -> subsystems -> aggregate result |
| algorithm loop | iteration, decision, stopping, or state transition is central | initialize -> update -> judge -> repeat |
| mixed topology | the paper contains more than one of the above | custom composition |

Most strong whole-paper figures use mixed topology.

## Step 4: Choose Containers After Topology

Question-number or section containers may orient the reader, but:

- they must not force false arrows;
- they must not hide cross-question merges;
- they must not turn parallel logic into a single chain;
- they must not duplicate a base model when a labeled extension relation is clearer;
- their internal nodes must follow the question's actual model structure.

## Step 5: Select High-Signal Results

Include only results that materially support the paper's conclusions, such as:

- a selected optimal route or strategy;
- a decisive numerical result;
- a comparison that changes the decision;
- a sensitivity result that supports stability;
- a risk or feasibility boundary.

Avoid generic nodes such as `输出结果` or `完成分析`.

## Rejection Gates

Reject the formal figure when:

- the topology is chosen before the evidence graph;
- every question has the same internal node pattern despite different logic;
- the main graph is a section-order chain with unsupported arrows;
- formal nodes contain repeated narrative-role prefixes;
- a result or conclusion cannot be traced to the paper;
- a feedback, merge, comparison, or loop in the paper is missing from the figure.
- a later-question extension is hidden inside duplicated question panels;
- the role is a model-interface system but transferred variables are unnamed.
