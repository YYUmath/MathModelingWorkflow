# WZU2026 A Final Submission Experience Distillation

- Project: `WZU2026_A_EV_Battery`
- Date: 2026-05-16
- Source artifact: final submitted paper PDF `A本科组(5).pdf`
- Text extract: `04_projects/WZU2026_A_EV_Battery/09_audit/final_submitted_paper_text_extract_2026-05-16.txt`
- Privacy note: the cover page was omitted from the text extract because it contains team member personal information.
- Positioning: this is a project-review training sample, not an official excellent-paper sample.

## 1. Evidence Boundary

The final submitted paper is not perfect in language and contains expression-level issues, but its structural logic is useful for workflow training. This distillation preserves:

1. task-to-model chain,
2. model-interface logic,
3. scenario-parameter boundary handling,
4. route selection and rejection reasons,
5. result-to-paper evidence chain,
6. writing and visualization lessons.

This distillation does not treat the final paper's wording as reusable style. Language weaknesses should become warning cases for abstract writing and final polishing.

## 2. Structural Logic That Worked

The strongest structural feature is the closed chain:

```text
problem requirements
-> policy compliance model
-> capacity-mass-energy coupling
-> scenario range model
-> capacity interval and Pareto filtering
-> sensitivity and robustness tests
-> policy and enterprise recommendation
```

Each later question reused earlier outputs:

| Question | Structural role | Output handed forward |
|---|---|---|
| Q1 | Build general policy-compliance and scenario multi-objective model | compliance margin, capacity result, Pareto logic |
| Q2 | Parameterize Q1 for the medium SUV and produce capacity intervals | scenario optima, policy/city/long/joint intervals |
| Q3 | Test key technology and cost parameters | capacity gain, sensitivity, robustness evidence |
| Q4 | Convert model outputs into policy and enterprise suggestions | recommendation evidence chain |

## 3. Modeling Decisions Worth Preserving

### 3.1 Separate certification compliance from user scenarios

The paper separates regulatory certification energy consumption from user-scenario energy consumption. This is essential whenever a standard or policy threshold coexists with user experience metrics.

Reusable rule:

```text
standard threshold != scenario performance
certification model -> compliance
scenario model -> experience and demand satisfaction
both -> final capacity recommendation
```

### 3.2 Use intervals and Pareto fronts instead of one fake optimum

Because several key parameters are scenario assumptions, the route avoids a single unconditional optimum. Capacity intervals, Pareto fronts, and representative solutions are more honest and easier to audit.

Reusable rule:

- use feasible intervals when parameters are uncertain;
- use Pareto filtering when objectives conflict;
- use representative solution only after explaining selection criteria;
- do not call it the universal optimum.

### 3.3 Treat missing engineering parameters as scenario parameters

The project correctly marks `x_b`, `eta`, `rho_s`, and lightweighting packages as scenario settings. This prevents false precision.

Reusable rule:

```text
missing parameter -> scenario table -> sensitivity/robustness -> conditional conclusion
```

### 3.4 Make Q4 depend on model outputs

The policy recommendation question works only when recommendations are linked to compliance margin, capacity interval, cost, sensitivity, robustness, and policy sources.

Reusable rule:

```text
recommendation = model result + source evidence + stated boundary
```

## 4. Lessons From Weaknesses

### 4.1 Abstract written question-by-question is clear but not mature

The submitted abstract follows Q1/Q2/Q3/Q4 order. This is readable, but it behaves more like a solution overview than a mature whole-paper distillation. For final polishing, the better pattern is:

```text
problem contradiction -> model chain -> core results -> validation evidence -> conclusion and implication
```

### 4.2 Multi-objective wording must match implementation

The paper uses multi-objective language, but implementation relies heavily on feasible screening, Pareto non-dominated filtering, and representative scoring. The wording should explicitly say this instead of implying a single analytic weighted objective.

Reusable warning:

- If the code uses Pareto filtering, write Pareto filtering.
- If the representative solution uses a score, explain the score.
- If weights are subjective, do not hide them.

### 4.3 Single-technology conclusions require evidence

The final paper mentions technology combinations such as CTC + aluminum. Since the problem does not provide verified single-technology reductions, this should be written as package-level scenario analysis, not factual ranking of real technologies.

Reusable warning:

- technology package scenario != real single-technology measured effect.

## 5. Recommended New Knowledge Cards

This review creates three new project-derived cards:

1. `WZU2026_A_question_chain_model_structure`
2. `WZU2026_A_after_body_abstract_distillation`
3. `WZU2026_A_pareto_interval_robustness_evidence_stack`

## 6. Skill Evolution Recommendation

| Insight | Suggested storage | Update SKILL.md now? | Reason |
|---|---|---|---|
| Abstract should be final-paper distillation | `chinese-paper-writer/references`, template, checklist | No | Already supported; needs more official excellent-paper evidence before becoming stricter |
| Modeling idea should include rejected routes | `modeling-idea-analyzer/checklists` | No | Existing skill already covers rejected models |
| Pareto + interval + robustness as evidence stack | knowledge card and visualization reference later | No | Useful, but one project case only |
| Scenario parameter boundary rule | existing validation card | No | Already captured |

## 7. Non-Reusable Parts

- Specific EV battery capacity values.
- Specific lightweighting package names and reductions as real industry facts.
- Submitted-paper wording.
- Any result not supported by retained code outputs or audit reports.
