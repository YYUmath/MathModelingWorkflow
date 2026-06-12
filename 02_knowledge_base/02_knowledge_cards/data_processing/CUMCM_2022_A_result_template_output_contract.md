---
card_id: CUMCM_2022_A_result_template_output_contract
source_case: CUMCM_2022_A_case_study
source_paper: official problem statement
evidence_source: official A problem archive and result templates
knowledge_type: data_processing
task_tags: [artifact_output, reproducibility]
model_tags: [simulation_output]
data_tags: [xlsx_template, time_series]
domain_tags: [wave_energy]
recommended_views: [code_reproduction, validation]
pipeline_position: result_export
input_type: simulated time-series results
output_type: official result workbooks
transferability: high
risk_of_blind_imitation: low
---

# Result Template as Output Contract

## 1. Source Position

- Source paper: official problem statement and attachment archive.
- Source case: `02_knowledge_base/01_case_studies/CUMCM_2022_A_case_study.md`.
- Evidence source: `result1-1.xlsx`, `result1-2.xlsx`, `result3.xlsx`.
- Corresponding subproblem: Q1 and Q3.
- Pipeline position: simulation result export.

## 2. Core Reusable Experience

When a mathematical modeling problem provides official result templates, the templates are part of the model-output contract. The code workflow should produce values that can be written into these workbooks, and the paper should not claim artifact consistency unless the files are generated or verified.

## 3. Applicable Conditions

- Official xlsx/csv/txt templates are required.
- Model outputs are time series, tables, schedules, routes, or decisions.
- Paper tables report selected values from a larger required artifact.

## 4. Unsuitable Conditions

- Problems with no formal output files.
- Exploratory analysis where no submission artifact is required.

## 5. Input

- Model output arrays or tables.
- Official template schema.
- Required time points or selected report rows.

## 6. Output

- Filled result workbook or verified export table.
- Artifact manifest linking code outputs to paper tables.

## 7. Method or Model Framework

```text
read official template
-> map model variables to template columns
-> export full result file
-> extract selected paper rows
-> verify paper table against exported workbook
```

## 8. Strengths

This prevents a common training error: treating paper tables as enough while ignoring required result files.

## 9. Reusable Parts

- Template schema audit.
- Code-output-to-workbook mapping.
- Paper-table consistency check.

## 10. Non-Reusable Parts

- Specific 2022_A workbook dimensions until schema audit is completed.
- A001's submitted files, which are unavailable.

## 11. Transferability

High. Template contracts recur across CUMCM problems.

## 12. Risk of Blind Imitation

Low. The principle is robust, but the schema must be read per problem.

## 13. Recommended Views

- data processing
- code reproduction
- validation

## 14. Suitable Previous and Next Modules

### Previous Modules

- simulation solver
- optimization output

### Next Modules

- artifact verification
- paper result table generation

## 15. Reproduction Suggestions

Use a workbook parser in the project environment to record sheet names, columns, required rows, and export targets before writing formal code.

## 16. Risks

- Mathematical risk: output variable signs or units mismatch template labels.
- Data risk: wrong time grid or frequency row.
- Evidence risk: submitted paper artifacts unavailable.
- Writing risk: reporting selected rows that do not match exported files.
