# HuaShuCup 2026 C Team Writing Style Baseline

## 1. Status

| Field | Value |
|---|---|
| baseline source | `CCM2603412.pdf` |
| user approval | confirmed 2026-08-25 |
| intended scope | this team's Chinese mathematical-modeling writing and delivery |
| baseline meaning | highest level the team reached under competition-time constraints |
| default use | first align future drafts to this profile, then improve incrementally |
| prohibited interpretation | do not treat reviewer improvement points as grounds to discard the team's overall style |
| provenance boundary | team baseline, not independently verified official excellent-paper language evidence |

## 2. Governing Principle

```text
team evidence and completed route
-> team-style baseline draft
-> human check: has it reached the team's current level?
-> preserve accepted structure and voice
-> apply bounded improvements from judges and artifact audits
-> human check: is the enhanced draft genuinely better?
```

Do not reverse this order. A concise or highly standardized draft is not an improvement if it loses the team's technical detail, question-by-question development, result density or delivery completeness.

## 3. Whole-Paper Architecture

Use the following structure as the primary baseline when the contest profile permits it:

```text
title
-> abstract with one paragraph per top-level question
-> keywords
-> problem restatement
-> assumptions and symbols
-> centralized problem analysis for every question
-> one full model-establishment-and-solution chapter per question
-> model analysis and validation
-> strengths and limitations
-> references
-> AI-use disclosure
-> reproducible code or support-material appendix when required
```

The centralized problem-analysis chapter should explain the modeling target, key difficulty, planned route and relation to adjacent questions before detailed derivation begins.

## 4. Abstract Style

### Surface structure

- One paragraph for each top-level question.
- Use explicit progression such as “首先—其次—再次—最后” when a paragraph contains several modeling stages.
- End with keywords closely tied to the actual model chain.

### Content packet for each question

1. task and modeling object;
2. data or mechanism basis;
3. mathematical model or decision structure;
4. solving action and algorithm role;
5. validation action;
6. principal numerical result;
7. result meaning, condition or downstream role;
8. nearby table or figure reference when useful.

The team baseline favors a technically dense abstract. Do not reduce it to a list of model names or a short high-level summary.

## 5. Question-Level Chapter Pattern

```text
question-specific framework figure
-> data, feature or mechanism analysis
-> sets, parameters and decision variables
-> constraint derivation with physical or task meaning
-> objective function and consolidated formulation
-> solution algorithm and implementation sequence
-> exact, small-scale or residual-based validation
-> overall result table
-> mechanism and regional/temporal detail figures
-> service, feasibility and boundary interpretation
```

Not every question needs every item, but omissions should follow the problem rather than a preference for brevity.

## 6. Paragraph And Sentence-Group Style

The preferred paragraph sequence is:

```text
state the local purpose
-> define the object or mechanism
-> introduce formula, algorithm, table or figure
-> give the concrete result
-> explain what the result means
-> connect it to the next model stage or conclusion
```

Preferred language characteristics:

- formal and direct Chinese competition-paper tone;
- clear logical markers rather than implicit jumps;
- formulas explained by their modeling role;
- tables and figures interpreted immediately with “由表/图可知”“说明”“表明”“因此”等 functional moves;
- precise quantities, units, comparators and conditions;
- explicit acknowledgment of feasibility, limitations and scenario boundaries.

Avoid chatty wording, unexplained English model lists, unsupported praise and extremely compressed conclusions.

## 7. Detail And Delivery Standard

Future drafts should at minimum match the source paper in these dimensions:

| Dimension | Team baseline expectation |
|---|---|
| problem coverage | every top-level question receives a complete response |
| technical depth | model variables, constraints, objectives and solving actions are visible |
| result density | principal numerical results and comparisons appear in abstract and body |
| model chain | downstream use of earlier results is explained |
| evidence | tables, figures, validation and mechanism interpretation are present where needed |
| delivery | source, figures, tables, AI disclosure and code/support artifacts are organized |

Do not default to the 9-page reconstruction as the team's writing style. It may provide a compression comparison, but the 143-page competition submission is the approved baseline for depth and structure.

## 8. Incremental Improvement Layer

After baseline acceptance, improve without changing the team's core voice:

1. remove editing reminders, placeholders and stale metrics;
2. enlarge or simplify figures that are unreadable at paper width;
3. add solver-appropriate convergence or solution-quality evidence;
4. centralize task-side, storage-side and joint contributions in one comparison;
5. strengthen transitions where several result figures are dispersed;
6. lock the abstract and body to the final result artifacts;
7. shorten only repeated explanation, never the core derivation or evidence chain by default.

## 9. Draft Review Protocol

Every major draft should be reviewed in two passes.

### Pass A: Team-style alignment

- Does the structure resemble the team's accepted paper architecture?
- Is each question developed to comparable technical depth?
- Are model, solver, validation, results and interpretation all present?
- Is the Chinese tone formal, explicit and information-dense?
- Would the team recognize this as its own working style?

If Pass A fails, revise toward the baseline before polishing.

### Pass B: Incremental enhancement

- Are judge-identified weaknesses repaired?
- Are figures and tables clearer without losing information?
- Are comparisons and module contributions more concentrated?
- Are solver claims and numerical versions better controlled?
- Has the enhancement preserved the team's voice and technical completeness?

The enhanced draft is accepted only when the team judges it better than the baseline draft.
