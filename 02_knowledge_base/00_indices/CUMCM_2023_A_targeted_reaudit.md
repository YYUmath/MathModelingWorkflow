# CUMCM 2023 A Targeted Re-Audit

Audit date: 2026-05-25

Scope: re-audit `CUMCM_2023_A_case_study.md` and `optical_efficiency_structured_search_pipeline.md` before any use as a problem-fit exemplar, scoring rubric, or Skill evidence.

## 1. Overall Judgment

| Item | Judgment |
|---|---|
| Problem-fit exemplar use | not ready |
| Pipeline maturity | keep `candidate`; add `needs_reaudit` warning |
| Skill upgrade use | forbidden until rated-output and template audit evidence exists |
| Case-study use | allowed with caution as a mechanism-evaluator reference |
| Main risk level | high for Q2/Q3 compliance, medium for broad model-chain learning |

Main conclusion:

```text
The optical-efficiency mechanism chain is reusable as a case reference.
The A0165 Q2/Q3 result route is not safe as a scoring or stable-pipeline exemplar until the 60 MW rated-output requirement and official result templates are independently audited.
```

## 2. Evidence Reviewed

| Evidence | Path | Key finding |
|---|---|---|
| Case study | `02_knowledge_base/01_case_studies/CUMCM_2023_A_case_study.md` | Q2/Q3 rated-output compliance is uncertain; OCR reads outputs around 43-44 MW, below the 60 MW requirement. |
| Pipeline pattern | `02_knowledge_base/03_pipeline_patterns/optical_efficiency_structured_search_pipeline.md` | Pattern correctly emphasizes evaluator-before-optimizer and rated-output audit, but maturity remains single-case candidate. |
| Prior usability review | `02_knowledge_base/00_indices/cumcm_prior_training_usability_review.md` | Explicitly requires targeted re-audit before problem-fit exemplar use. |
| Reproduction note | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2023_A_reproduction_note.md` | Original code/result templates unavailable; reliable target is reconstructed workflow, not OCR appendix code. |
| Modeling idea report | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2023_A_modeling_idea_report.md` | Minimum feasibility tests require rated-output audit, template audit, and component validation. |
| Presentation note | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2023_A_presentation_note.md` | Strong paper claims require rated-output and template audit table. |
| Skill evolution note | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2023_A_skill_evolution.md` | Does not recommend `SKILL.md` edits from this single case. |

## 3. Targeted Issue Table

| ID | Issue | Severity | Location | Revision suggestion |
|---|---|---|---|---|
| A-01 | Q2/Q3 may not satisfy the official 60 MW rated average thermal output requirement. | P0 | case study sections 3, 5, 11 | Recompute or image-check Q2/Q3 results and audit `result2.xlsx`/`result3.xlsx` before any exemplar use. |
| A-02 | Submitted result workbooks are unavailable. | P0 | artifact verification | Do not claim body tables match official templates; require reconstructed template export. |
| A-03 | Appendix code is OCR-only and not runnable. | P0 | reproduction note | Rebuild evaluator and optimizer from official problem/guidance rather than copying OCR code. |
| A-04 | Ternary search and Monte Carlo height adjustment are author choices with insufficient optimality evidence. | P1 | model route | Preserve as paper-specific; require structured-search justification or baseline comparison. |
| A-05 | Unit-area output and total rated output can be confused. | P0 | model interface | Add an explicit indicator gate separating unit-area power, total annual average output, and rated threshold. |
| A-06 | Component-efficiency graphics may appear credible without validating each component. | P1 | presentation layer | Require component table plus toy validations for reflection, shadow/blocking, and truncation. |

## 4. Model Interface Review

| Previous stage | Output | Next stage | Input | Interface quality | Problem | Revision |
|---|---|---|---|---|---|---|
| Official constants and attachment | location, receiver, field, mirror coordinates | solar and mirror geometry | geometry and time parameters | strong | workbook schema not deeply parsed | Parse attachment and constants into explicit tables. |
| Solar position | sun vector and DNI | mirror normal computation | sun vector | strong | formula OCR noise | Rebuild formulas from official problem/guidance and validate on one-mirror case. |
| Mirror geometry | normals, vertices, reflected rays | shadow/blocking and truncation | local coordinates and rays | medium-high | component code unavailable | Add toy-case validations and convergence checks. |
| Component efficiencies | cosine, shadow, blocking, truncation, atmosphere | aggregate output | efficiency components and mirror area | strong if units fixed | unit-area vs total-output confusion risk | Add indicator table with units and total mirror area. |
| Q1 evaluator | reusable optical score | Q2/Q3 optimizer | evaluator callback | conceptually strong | optimizer output may fail 60 MW | Rated-output gate must be independent from objective. |
| Optimizer output | layout and dimensions | result templates and conclusion | design variables | weak until audited | submitted workbooks unavailable | Reconstruct template export and constraint audit. |

## 5. Allowed And Forbidden Use

| Use | Decision | Reason |
|---|---|---|
| Case reference for mechanism evaluator before optimizer | allowed with caution | Broad model chain is source-supported and pedagogically useful. |
| Knowledge card lookup for coordinate/evaluator interfaces | allowed with caution | Cards preserve transferable interfaces and pitfalls. |
| Candidate route in route comparison | allowed only with explicit warning | Route still requires hard rated-output and template audit. |
| Problem-fit exemplar | forbidden for now | Q2/Q3 compliance against 60 MW is unverified and possibly inconsistent. |
| Numerical benchmark | forbidden | Original code/result templates are unavailable. |
| Product scoring rubric | forbidden | Would encode unverified paper-body claims. |
| Skill rule or stable pipeline evidence | forbidden | Single case plus unresolved P0 compliance issue. |

## 6. Reproduction Requirements Before Promotion

Minimum reproduction target:

```text
load official constants and attachment
-> compute solar state and DNI
-> compute mirror normals and vertices
-> compute cosine, shadow/blocking, atmospheric, and truncation efficiencies
-> reproduce Problem 1 tables
-> generate Q2/Q3 candidate layouts
-> fill result2.xlsx and result3.xlsx
-> audit rated output, spacing, radius, dimensions, and template completeness
```

Required artifacts:

| Artifact | Purpose |
|---|---|
| `q1_efficiency_component_table.csv` | verify evaluator components. |
| `rated_output_audit.csv` | prove or disprove 60 MW compliance. |
| `layout_constraint_audit.csv` | verify spacing, radius, exclusion, size, and height constraints. |
| `result2.xlsx`, `result3.xlsx` | official-template export from reproduced output. |
| `artifact_manifest.csv` | map outputs to scripts and inputs. |
| `reproduction_report.md` | record comparison to A0165 as paper-body claims only. |

## 7. Pipeline Decision

| Pipeline | Current maturity | Re-audit decision | Required change |
|---|---|---|---|
| `optical_efficiency_structured_search_pipeline` | `candidate` | remain `candidate`; mark as `needs_reaudit` and forbidden as Skill evidence | add validation evidence field pointing to this re-audit and maturity note clarifying restriction |

Do not promote this pipeline to `validated_reference` from document review alone.

## 8. Skill Evolution Decision

| Potential insight | Decision | Reason |
|---|---|---|
| Physical evaluator before optimizer | keep as support-layer candidate | Reusable, but already represented in cards/pipeline; needs more cases before Skill rule. |
| Rated-output and template audit gate | high-priority checklist candidate after reproduction | Important P0 issue, but no working audit yet. |
| Structured search before black-box heuristic | support-layer warning candidate | Useful but should be generalized across more mechanism/optimization cases. |
| Heliostat optical formulas | do not update Skill | Domain-specific and formula-level evidence is OCR-noisy. |
| A0165 exact search parameters | do not generalize | Author choice without reproduction. |

## 9. Current Status After Re-Audit

Status:

```text
needs_reaudit confirmed
candidate retained
problem-fit exemplar forbidden
Skill evidence forbidden
targeted reproduction required
```

This is a productive result: the route is not discarded, but its dangerous use cases are explicitly blocked.
