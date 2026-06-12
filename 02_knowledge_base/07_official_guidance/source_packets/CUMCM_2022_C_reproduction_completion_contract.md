# CUMCM 2022 C Reproduction Completion Contract

- Created: 2026-05-26
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md`
- Related pipeline: `02_knowledge_base/03_pipeline_patterns/compositional_data_weathering_classification_pipeline.md`
- Current maturity: `validated_reference`
- Target maturity after completion: `reusable_template_ready` candidate
- Boundary: this contract does not claim C155 numerical reproduction.

## 1. Completion Goal

Complete a reproducible compositional-data classification closure:

```text
official workbook audit
-> compositional preprocessing contract
-> baseline classification and clustering
-> unknown-sample prediction interface
-> sensitivity and association comparison
-> artifact manifest and paper-claim boundary
```

The target is a reusable competition workflow for composition data, not C155's exact decision-tree thresholds or unknown labels.

## 2. Required Inputs

| Input | Required status | Notes |
|---|---|---|
| official problem statement | readable | already recorded in source packet |
| official attachment workbook | readable and schema-audited | `表单1`, `表单2`, `表单3` |
| excellent paper OCR | readable with confidence limits | used only for route comparison |
| official guidance OCR | readable with confidence limits | used for warnings and audit gates |
| original C155 code/result files | unavailable | keep numerical reproduction confidence low |

## 3. Required Output Artifacts

| Artifact | Purpose | Promotion relevance |
|---|---|---|
| workbook schema audit table | verifies sheets, rows, columns, missing cells, row sums | required for template-readiness |
| preprocessing contract table | records normalization, zero handling, CLR/alternative transform, inverse interpretation | required |
| baseline classifier report | records model, cross-validation or holdout, confusion table, fragile labels | required |
| unknown-sample prediction table | shows Sheet 3 processed through identical pipeline | required |
| clustering stability report | compares cluster counts, feature sets, or perturbations | required |
| association comparison table | compares raw vs transformed association warnings | recommended |
| artifact manifest | maps each output to producing script and downstream claim | required |

## 4. Minimum Command Contract

Future implementation should expose one repository-root command, for example:

```text
python run_all.py --case CUMCM_2022_C_composition_demo
```

If no global `run_all.py` exists yet, a case script is acceptable only if it records:

1. exact command;
2. input workbook path;
3. output directory;
4. random seed;
5. generated artifacts;
6. paper claims supported and unsupported.

## 5. Acceptance Checks

| Check | Pass condition |
|---|---|
| row-sum audit | invalid rows are listed, not silently dropped |
| preprocessing identity | known and unknown samples use the same transform and feature columns |
| validation humility | no perfect-performance claim without independent validation |
| sensitivity | labels or clusters are tested under at least one perturbation or feature-set change |
| closure warning | raw correlation or grey relational results are not treated as composition-safe by default |
| artifact traceability | every table or figure has a producing command and source data |

## 6. Do Not Upgrade Yet

Even after this contract is completed, do not update `SKILL.md`.

Allowed next action:

1. ask `skill-evolution-manager` whether a support-layer checklist/template proposal is justified;
2. keep any proposal limited to references, templates, checklists, or scripts;
3. require human approval before editing Skill support files.

Forbidden:

1. C155 exact thresholds as reusable rules;
2. C155 exact unknown labels as benchmark truth;
3. grey relational analysis as a default composition method;
4. OCR appendix code as a Skill script.
