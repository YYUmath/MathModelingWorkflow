# CUMCM 2025 C Repeated-Observation Unit Contract

| Field | Value |
|---|---|
| card_id | `CUMCM_2025_C_repeated_observation_unit_contract` |
| source_material | official Problem C workbook; 2025 C official lecture; C023 and C132 official display papers |
| source_case | `CUMCM_2025_C_C023`; `CUMCM_2025_C_C132` |
| evidence_source | official workbook descriptive audit; lecture pages 49--52; case-study evidence tables |
| knowledge_type | data_processing / validation_pattern |
| task_tags | `repeated_measures; grouped_validation; data_semantics; leakage_prevention` |
| model_tags | `mixed_effects; grouped_split; subject_level_evaluation` |
| data_tags | `maternal_code; repeated_NIPT; gestational_week; class_imbalance` |
| domain_tags | `clinical_statistics; general_panel_data` |
| recommended_views | `validation_view; prediction_view; classification_view` |
| pipeline_position | before candidate model selection and before any train/test split |
| input_type | row-level records plus stable subject/group identifier |
| output_type | observation-unit declaration, group-aware split and independence assumptions |
| applicable_conditions | multiple rows arise from the same person, item, device, site, batch, trajectory or time series |
| unsuitable_conditions | rows are independently sampled units and this has been verified |
| reusable_parts | Count records per group; define estimation and validation units; keep one group on one side of a split; use random/group effects when the scientific relation requires them. |
| non_reusable_parts | C023/C132 model forms, thresholds and reported performance. |
| transferability | high |
| risk_of_blind_imitation | low |
| recommended_combinations | `model-validity-auditor`; `model-feasibility-tester`; relevant data-modeling expert |
| reproduction_suggestions | Report row count, unique-group count, repeat-count distribution and split leakage audit before model comparison. |

## Core rule

The row is not automatically the observational unit. Write and validate in the order:

```text
recording mechanism
-> stable group or subject
-> within-group repetition/time order
-> admissible independence assumption
-> estimation model
-> group-safe validation
```

Random row splitting is invalid when the same group appears in training and validation and the target can be learned from that shared identity or trajectory.

