# APMCM 2024 CN C Cross-Domain QUBO Scenario Generalization

| Field | Value |
|---|---|
| card_id | `APMCM_2024_CN_C_cross_domain_qubo_scenario_generalization` |
| source_material | APMCM 2024 Chinese track C attachments 3-6, cross-domain QUBO/CIM application papers |
| source_case | `06_outputs/apmcm_reference_drafts/2024_cn_optimization_batch/APMCM_2024_CN_C_qubo_attachments_deep_reading.md` |
| evidence_source | official problem-package attachments only; not official excellent papers or post-contest guidance |
| knowledge_type | writing_pattern |
| task_tags | `scenario_generalization; qubo_modeling; application_transfer; innovation_writing` |
| model_tags | `QUBO; CIM; binary_assignment; subset_selection; bit_scale_estimate` |
| data_tags | `task_resource_matrix; beam_candidate; docking_candidate; training_data_binary_encoding` |
| domain_tags | `computing_scheduling; communications; molecular_docking; machine_learning; logistics` |
| recommended_views | `writing_view; optimization_view` |
| pipeline_position | C-question extension and innovation explanation |
| input_type | candidate application scenario with binary assignment, selection, matching, partitioning, or discretized training decisions |
| output_type | scenario-specific QUBO variable definition, objective/penalty sketch, and bit-count order estimate |
| applicable_conditions | competition questions asking teams to propose a new QUBO application scenario with commercial or academic value |
| unsuitable_conditions | vague domain descriptions without binary decisions, constraints, or a computable QUBO expression |
| reusable_parts | Use the cross-domain pattern: domain bottleneck, binary decision, QUBO objective/penalties, solver comparison, bit-scale estimate, and limitation. |
| non_reusable_parts | Specific performance claims, acceleration ratios, hardware results, and domain-specific formulas from the attachment papers. |
| transferability | high |
| risk_of_blind_imitation | medium-high |
| recommended_combinations | `chinese-paper-writer`; `optimization-modeling-expert`; `model-validity-auditor` |
| reproduction_suggestions | Draft a scenario table with objects, binary variables, constraints, objective terms, and bit count before writing any value claim. |

## Transfer Note

For APMCM C-style extension questions, a new scenario is acceptable only if it contains a real QUBO structure. Domain labels such as AI, finance, or biomedicine are not enough.
