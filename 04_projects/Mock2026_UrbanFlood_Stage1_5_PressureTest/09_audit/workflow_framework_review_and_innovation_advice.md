# Workflow Framework Review and Innovation Advice

Project: `Mock2026_UrbanFlood_Stage1_5_PressureTest`

Date: 2026-05-28

## 1. Overall Judgment

The current workflow is now closer to real mathematical modeling practice than the earlier skill-centric chain. It no longer starts from model names. It starts from problem reading, task direction, domain knowledge, professional-domain modeling baseline, route opening, route comparison, feasibility testing, code results, visualization evidence, paper drafting, and final audit.

The most important improvement is Stage 3.5. It gives the team a professional baseline before route selection, which reduces the risk of using generic models that are mathematically tidy but professionally hollow.

The remaining risk is stage friction. The full chain is rigorous, but a live competition team may feel it is too heavy unless each stage has a compact “competition mode” output and a fuller “training mode” output.

## 2. Framework-Level Findings

| Finding | Why It Matters | Suggested Optimization |
|---|---|---|
| Domain baseline works, but source-to-formula traceability is still implicit. | Professional modeling quality depends on knowing which formulas are standards, which are literature choices, and which are assumptions. | Add a `domain evidence map`: source -> variable -> formula -> assumption -> model consequence. |
| Route design now opens ideas, but branch memory is not yet formal. | During competitions, abandoned routes often disappear, causing repeated debates or unjustified route switching. | Add a `route hypothesis ledger` that records conservative, moderate, and high-risk route hypotheses, tests, decisions, and rollback triggers. |
| Feasibility testing runs, but model debt is not tracked. | Every quick competition model carries unresolved assumptions. These debts must be visible before writing claims. | Add a `model debt register`: unresolved assumptions, likely impact, required validation, paper wording constraint. |
| Paper writing is traceable, but evidence storyboard could start earlier. | Excellent papers often feel coherent because figures, tables, formulas, and conclusions are planned together. | Add a Stage 5.5 “evidence storyboard”: expected conclusion -> required figure/table -> required code output -> validation need. |
| Final audit catches overclaiming, but calibration readiness is not a first-class object. | Many modeling failures are not code failures; they are parameter and reality-fit failures. | Add a `calibration ladder`: synthetic/proxy -> literature parameter -> official data -> observed calibration -> sensitivity closure. |
| Interface audit is useful but naming can distort thinking. | Users may feel the workflow talks like software engineering rather than mathematical modeling. | Keep it internal, but present it as “model chain consistency and evidence transfer” in human-facing reports. |
| The current workflow has many stages, but no fast-mode compression. | Competition time pressure needs a way to compress without losing critical checks. | Define three modes: full training mode, competition standard mode, emergency mode. Each mode keeps hard gates but varies output length. |

## 3. Innovative Workflow Ideas

### 3.1 Professional Contradiction Pass

Before final route selection, force a short contradiction review between:

- `professional-domain-modeling-expert`: Does the route violate domain mechanisms?
- `modeling-idea-analyzer`: Does the route leave modeling opportunity on the table?
- `model-validity-auditor`: What would make the result unverifiable?

This can prevent two common failures: blindly stable routes and flashy but hollow innovation.

### 3.2 Route Innovation Budget

Give each route an explicit innovation budget:

| Innovation Level | Allowed Use | Required Evidence |
|---|---|---|
| Low | Baseline method, stable scoring, simple regression | Must answer all questions reliably |
| Medium | Mechanism-informed index, structured optimization, calibrated simulation | Must show better fit, better decision value, or better paper explanation |
| High | Hydrodynamic simulation, multi-agent simulation, advanced stochastic optimization | Must have data, runtime, and fallback route |

This helps balance “not mediocre” and “not overcomplicated”.

### 3.3 Formula Provenance Ledger

For each formula, record:

- source type: official standard, textbook, paper, project assumption, pressure-test assumption;
- parameter source;
- unit check;
- calibration status;
- where it appears in code and paper.

This directly addresses the user concern that mathematical modeling should be professional, not formula-stacking.

### 3.4 Evidence Storyboard Before Coding

Before formal coding, create a one-page storyboard:

| Expected claim | Required metric | Required table/figure | Code output | Failure trigger |
|---|---|---|---|---|

This makes plots and code serve the paper, instead of producing generic charts after the fact.

### 3.5 Model Debt Register

Treat unresolved assumptions as explicit debt:

| Debt | Why accepted now | Risk if false | How to test | Paper wording constraint |
|---|---|---|---|---|

This is especially useful in live competitions where time constraints force simplifications.

## 4. Suggested Skill/Template Evolution

| Target | Proposed Addition | Priority |
|---|---|---|
| `professional-domain-modeling-expert` | Template: formula provenance and calibration table | P0 |
| `pipeline-pattern-matcher` | Template: route hypothesis ledger and innovation budget | P0 |
| `model-feasibility-tester` | Checklist: baseline/moderate/high-risk mini-experiment comparison | P0 |
| `code-reproduction-orchestrator` | Template: paper artifact manifest and conclusion ID mapping | P1 |
| `visualization-designer` | Template: evidence storyboard and annotated figure upgrade checklist | P1 |
| `model-validity-auditor` | Checklist: model debt register and calibration ladder | P1 |
| `chinese-paper-writer` | Template: same-type excellent paper structure comparison sheet | P1 |

## 5. Recommended Next Stage

The next most valuable test is not another synthetic topic with the same structure. It should be a real official training problem with messy attachments and a same-type excellent paper, then run:

1. Stage 1-5 with professional-domain baseline.
2. Stage 5.5 evidence storyboard.
3. Stage 6-10 with at least two competing route branches.
4. Stage 11-13 with artifact manifest and paper draft.

The goal should be to test whether the workflow can handle real data friction, not just clean synthetic data.
