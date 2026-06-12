# APMCM 2024 CN C Business-to-QUBO Encoding

| Field | Value |
|---|---|
| card_id | `APMCM_2024_CN_C_business_to_qubo_encoding` |
| source_material | APMCM 2024 Chinese track official problem statement C |
| source_case | `06_outputs/apmcm_reference_drafts/2024_cn_optimization_batch/APMCM_2024_CN_C_qubo_logistics_extraction.md` |
| evidence_source | official problem statement only; no official excellent paper full text or post-contest guidance found |
| knowledge_type | model_module |
| task_tags | `logistics_optimization; qubo_modeling; solver_driven_modeling; constrained_optimization` |
| model_tags | `QUBO; binary_encoding; penalty_term; CIM; simulated_annealing` |
| data_tags | `supply_demand; transport_cost; travel_time; vehicle_capacity; air_transport_cost` |
| domain_tags | `logistics; transportation; supply_chain; quantum_optimization` |
| recommended_views | `optimization_view; validation_view; model_interface_view` |
| pipeline_position | solver-specific encoding after interpretable business optimization |
| input_type | business optimization variables, costs, capacities, timing, and cooperation constraints |
| output_type | QUBO variable encoding, objective terms, penalty terms, and decoded candidate plan |
| applicable_conditions | problems where the statement explicitly requests QUBO/CIM or where binary combinatorial structure is central |
| unsuitable_conditions | problems where continuous decisions dominate or where QUBO encoding hides rather than clarifies the original constraints |
| reusable_parts | Start with a readable logistics or allocation model, then encode binary decisions and penalty terms; keep every QUBO term traceable to a business objective or constraint. |
| non_reusable_parts | APMCM C's specific city set, company quantities, truck costs, and Kaiwu SDK requirement. |
| transferability | medium-high |
| risk_of_blind_imitation | high |
| recommended_combinations | `optimization-modeling-expert`; `model-interface-auditor`; `model-feasibility-tester` |
| reproduction_suggestions | Before using a QUBO solver, test a tiny logistics instance where the decoded solution can be manually checked. |

## Transfer Note

This card does not promote QUBO as a default logistics method. It records how to avoid black-box solver writing when a competition problem explicitly asks for a QUBO formulation.
