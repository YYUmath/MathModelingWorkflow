# CUMCM 2024 B Uncertainty-Decision Completion Contract

- Created: 2026-05-26
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2024_B_case_study.md`
- Related pipeline: `02_knowledge_base/03_pipeline_patterns/sampling_estimation_expected_profit_decision_pipeline.md`
- Current maturity: `validated_reference`
- Target maturity after completion: `reusable_template_ready` candidate
- Boundary: this contract does not promote B159's Bayesian route as default.

## 1. Completion Goal

Complete a sampled-parameter-to-decision reproduction:

```text
official cost and defect-rate parameters
-> sampling plan boundary
-> parameter status table
-> expected-profit enumeration
-> quality-state transition audit
-> uncertainty rerun
-> decision-change table and artifact manifest
```

## 2. Required Inputs

| Input | Required status | Notes |
|---|---|---|
| official problem statement | readable | source of cost, price, defect-rate, inspection/disassembly rules |
| official guidance OCR | readable | source of common mistakes and decision-basis requirements |
| B159 paper OCR | readable with limitations | use as route comparison, not executable source |
| original code/result files | unavailable | keep numerical reproduction confidence low |

## 3. Required Output Artifacts

| Artifact | Purpose |
|---|---|
| parameter-source table | traces cost, price, loss, defect rate, and sampling quantities |
| sampling boundary table | records sample size, acceptance/rejection threshold, confidence/risk meaning |
| strategy-code table | enumerates inspection/disassembly decisions before ranking |
| expected-profit table | includes indicator definitions and units |
| quality-state transition table | prevents uninspected recycled parts from becoming known-good |
| uncertainty rerun table | shows how Q4 changes decisions when defect-rate representation changes |
| artifact manifest | maps outputs to producing script and conclusion |

## 4. Minimum Command Contract

Future implementation should expose one repository-root command, for example:

```text
python run_all.py --case CUMCM_2024_B_sampling_decision_uncertainty
```

The command should separate deterministic Q2/Q3 decisions from Q4 uncertainty propagation. Q4 should change the defect-rate input representation, not unrelated model logic.

## 5. Acceptance Checks

| Check | Pass condition |
|---|---|
| parameter gate | every cost, price, defect rate, and loss has a source |
| sampling gate | both sample size and threshold/risk meaning are recorded |
| strategy gate | all compared strategies have definitions before ranking |
| state gate | part status is unknown, known-good, known-bad, inspected, or uninspected |
| uncertainty gate | uncertainty propagation changes only the uncertain parameter representation |
| writing gate | decision table includes indicator definitions and units |

## 6. Do Not Upgrade Yet

Allowed next action after completion:

1. propose a support-layer checklist only through `skill-evolution-manager`;
2. keep the evidence as sampling-decision pattern, not a production-quality-control Skill.

Forbidden:

1. B159 exact Bayesian prior as default;
2. B159 sample-size function as default;
3. treating estimated defect rates as exact constants;
4. new Skill creation from one case.
