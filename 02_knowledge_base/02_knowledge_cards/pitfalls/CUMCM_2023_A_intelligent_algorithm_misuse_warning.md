# CUMCM 2023 A Intelligent Algorithm Misuse Warning

| Field | Value |
|---|---|
| card_id | `CUMCM_2023_A_intelligent_algorithm_misuse_warning` |
| source_material | official guidance; A0165 official excellent paper |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2023_A_case_study.md` |
| evidence_source | Wu guidance OCR pages 36-37; A0165 OCR pages 17-24 |
| knowledge_type | pitfall |
| task_tags | `optimizer_selection; heuristic_misuse; structural_information; model_validity` |
| model_tags | `genetic_algorithm; particle_swarm; simulated_annealing; grey_wolf; structured_search` |
| data_tags | `design_variables; fitness_function; feasibility_constraints; layout_parameters` |
| domain_tags | `heliostat_field; layout_optimization; general_competition_modeling` |
| recommended_views | `optimization_view; validation_view` |
| pipeline_position | modeling-idea analysis before solver selection |
| input_type | candidate optimizer and design-variable definition |
| output_type | accept/reject decision for optimizer choice |
| applicable_conditions | high-dimensional optimization problems where fashionable heuristics are tempting but variables, constraints, or fitness are unclear |
| unsuitable_conditions | problems where heuristic variables, repair rules, fitness, and quality evidence are already explicit and justified |
| reusable_parts | Reject black-box intelligent algorithms when they hide parameter expression, feasibility, fitness, or structural information. |
| non_reusable_parts | The official lecture's exact list of algorithms as a universal ban; other problems may justify them with enough evidence. |
| transferability | high |
| risk_of_blind_imitation | high |
| recommended_combinations | `modeling-idea-analyzer`; `optimization-modeling-expert`; `model-validity-auditor` |
| reproduction_suggestions | Before using a heuristic, write variable encoding, feasibility repair, fitness definition, baseline comparison, and constraint-violation audit. |
