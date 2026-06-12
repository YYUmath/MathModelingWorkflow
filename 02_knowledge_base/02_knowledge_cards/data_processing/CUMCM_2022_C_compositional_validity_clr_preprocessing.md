---
card_id: CUMCM_2022_C_compositional_validity_clr_preprocessing
source_case: CUMCM_2022_C_case_study
source_paper: C155 official excellent paper
evidence_source: official problem statement; official attachment; CUMCM_2022_C_official_guidance_note; C155 OCR pages 4-5
knowledge_type: data_processing
task_tags: [data_preprocessing, compositional_data, validity_audit]
model_tags: [CLR_transform, normalization, zero_handling]
data_tags: [percentage_components, xlsx_attachment, row_sum_rule]
domain_tags: [archaeological_glass, chemical_composition]
recommended_views: [data_processing, model_validity_audit]
pipeline_position: source_data_to_model_matrix
input_type: official component-percentage workbook
output_type: valid transformed component matrix
transferability: high
risk_of_blind_imitation: high
---

# Compositional Validity and CLR Preprocessing

## 1. Source Position

- Source paper: C155 official excellent paper.
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md`.
- Evidence source: official C-problem statement, official attachment, official guidance, C155 OCR.
- Corresponding subproblem: all C subproblems.
- Pipeline position: official workbook to valid model matrix.

## 2. Core Reusable Experience

When the data are component percentages, preprocessing is part of the model. The workflow must record the official validity rule, missing-value rule, normalization rule, and transformation rule before classification, clustering, or association analysis.

## 3. Applicable Conditions

- Variables are parts of a whole, proportions, or percentages.
- Component sums are expected to be fixed or near fixed.
- Later models use distances, covariance, correlation, classification, or clustering.

## 4. Unsuitable Conditions

- Variables are independent measurements without a closure constraint.
- The problem explicitly asks for raw absolute amounts rather than compositions.
- Zero values cannot be handled or justified before log-ratio transformation.

## 5. Input

- Workbook or table of component percentages.
- Official component-sum validity rule.
- Missing-value explanation.

## 6. Output

- Valid rows and removed rows.
- Normalized component matrix.
- Transformed component matrix, such as CLR or ILR.
- Zero-handling note.

## 7. Method or Model Framework

```text
read official workbook
-> audit sheet schema
-> compute component sums
-> apply official valid-data rule
-> handle nondetected components
-> normalize to constant sum
-> apply composition-aware transformation
-> feed later models
```

## 8. Strengths

This contract prevents downstream models from silently violating the problem's compositional-data nature.

## 9. Reusable Parts

- Sheet-schema audit.
- Component-sum validity table.
- Normalization and transformation record.
- Warning that preprocessing choices affect every later result.

## 10. Non-Reusable Parts

- C155's exact formula notation from OCR.
- C155's exact downstream results.
- The exact row IDs unless the same official dataset is used.

## 11. Transferability

High. Many chemical, nutritional, mineral, microbiome, budget-share, and ratio-composition problems share this data structure.

## 12. Risk of Blind Imitation

High. Applying CLR directly with zeros or skipping the inverse-transform explanation can produce invalid or uninterpretable results.

## 13. Recommended Views

- data processing
- model validity audit
- code reproduction

## 14. Suitable Previous and Next Modules

Previous modules:

- official-source inventory;
- attachment schema audit.

Next modules:

- factor association analysis;
- classification and clustering;
- component association analysis.

## 15. Reproduction Suggestions

Create a small data-audit script that outputs sheet dimensions, headers, row sums, invalid row IDs, missing-value counts, normalization rule, and transformed-data dimensions.

## 16. Risks

- Mathematical risk: log-ratio transformation is undefined for zeros without a replacement rule.
- Data risk: over-deleting valid rows changes sample balance.
- Writing risk: saying "data cleaned" without listing the official rule and affected rows.
