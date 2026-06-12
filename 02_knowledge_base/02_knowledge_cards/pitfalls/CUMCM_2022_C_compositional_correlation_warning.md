---
card_id: CUMCM_2022_C_compositional_correlation_warning
source_case: CUMCM_2022_C_case_study
source_paper: official C guidance and C155 official excellent paper
evidence_source: CUMCM_2022_C_official_guidance_note; C155 OCR pages 25-29
knowledge_type: pitfall
task_tags: [association_analysis, correlation, compositional_data]
model_tags: [Pearson_correlation, CLR_transform, grey_relation, mutual_information]
data_tags: [component_percentages, closed_composition]
domain_tags: [chemical_composition, archaeological_glass]
recommended_views: [model_validity_audit, data_analysis]
pipeline_position: association_analysis_audit_gate
input_type: component association analysis route
output_type: composition-aware warning and correction requirements
transferability: high
risk_of_blind_imitation: high
---

# Compositional Correlation Warning

## 1. Source Position

- Source paper: C155 official excellent paper and official C guidance.
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md`.
- Corresponding subproblem: Q4.
- Pipeline position: association-analysis audit gate.

## 2. Core Reusable Experience

Raw component percentages are closed: increasing one component's proportion can force others down even if absolute quantities are unrelated. Therefore raw Pearson correlation on percentages can produce misleading negative associations.

## 3. Applicable Conditions

- Variables are parts of a whole.
- The task asks for correlation, association, network, or component relationship.
- The data are normalized or constrained to sum to a constant.

## 4. Unsuitable Conditions

- Variables are independent absolute amounts.
- The data have been transformed with a suitable composition-aware method and interpreted correctly.

## 5. Input

- Proposed association matrix or correlation model.
- Component matrix and preprocessing rule.

## 6. Output

- Warning about closure effects.
- Recommendation to use transformed-space or composition-aware association analysis.
- Limitation statement if using raw correlations or grey relation.

## 7. Typical Failure Modes

| Failure mode | Why risky | Correction |
|---|---|---|
| Raw Pearson correlation on percentages | Closure induces artificial negative correlation. | Use CLR/ILR transformed data or composition-aware covariance methods. |
| Association result without zero handling | Log-ratio transform may be invalid. | State zero replacement or alternative method. |
| Grey relation treated as universal association | It may rank curve similarity without solving compositional closure. | Justify why the measure answers the official question and report limitations. |
| Comparing types without same preprocessing | Type difference may be preprocessing artifact. | Apply identical transformation and variable set before comparison. |

## 8. Strengths

This pitfall card directly targets a common but subtle statistical error in composition-data problems.

## 9. Reusable Parts

- Closure-effect explanation.
- Transformed-space association requirement.
- Limitation language for raw association outputs.

## 10. Non-Reusable Parts

- C155's exact grey relational values.
- Official lecture's example matrix as a universal result.

## 11. Transferability

High. This applies to chemistry, ecology, microbiome, geochemistry, nutrition, budget shares, and any closed-composition dataset.

## 12. Risk of Blind Imitation

High. Raw correlations are familiar and tempting, but often invalid for compositional data.

## 13. Recommended Views

- model validity audit
- statistical data analysis
- visualization

## 14. Suitable Previous and Next Modules

Previous modules:

- compositional preprocessing;
- feature matrix construction.

Next modules:

- association modeling;
- final paper limitations.

## 15. Reproduction Suggestions

Compare at least raw correlation and transformed-space correlation. If conclusions differ, explain the closure effect and avoid overclaiming.

## 16. Risks

- Too technical an explanation can obscure the paper narrative.
- Advanced composition-aware methods may be hard to implement under competition time.
