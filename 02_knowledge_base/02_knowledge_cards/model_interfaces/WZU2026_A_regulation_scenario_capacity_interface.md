---
card_id: WZU2026_A_regulation_scenario_capacity_interface
source_case: 04_projects/WZU2026_A_EV_Battery/03_notes/final_optimized_route.md
source_paper: project:WZU2026_A_EV_Battery
evidence_source: 04_projects/WZU2026_A_EV_Battery/03_notes/final_optimized_route.md; 04_projects/WZU2026_A_EV_Battery/04_models/optimized_model_formula_version.md; 04_projects/WZU2026_A_EV_Battery/09_audit/final_optimized_validity_audit.md
knowledge_type: model_interface
task_tags: policy_compliance; scenario_analysis; capacity_interval; multi_stage_modeling
model_tags: regulation_threshold; mass_energy_coupling; pareto_analysis; robustness
data_tags: standard_clause; scenario_parameter; compact_result_table
domain_tags: EV_battery; vehicle_mass; energy_consumption_standard
recommended_views: mechanism_view; optimization_view; validation_view
pipeline_position: model_chain_design
input_type: policy_standard; vehicle_scenario_parameters
output_type: capacity_interval; compliance_margin; scenario_recommendation
transferability: medium-high
risk_of_blind_imitation: medium
---

# Knowledge Card: Regulation-Scenario-Capacity Interface

## 1. Source position

- Source paper: project `WZU2026_A_EV_Battery`
- Source case: `04_projects/WZU2026_A_EV_Battery/03_notes/final_optimized_route.md`
- Evidence source: final route, optimized model formula version, final validity audit
- Corresponding subproblem: EV battery capacity compliance and recommendation chain
- Pipeline position: model chain design

## 2. Core reusable experience

When a problem mixes policy thresholds, engineering mass coupling, usage scenarios, and decision recommendations, separate the interfaces explicitly:

```text
policy standard -> threshold model
capacity and lightweighting -> mass model
mass -> certification energy model
usage scenario -> use energy/range model
threshold and scenarios -> capacity interval and Pareto comparison
model outputs + policy evidence -> recommendations
```

## 3. Applicable conditions

- The problem contains a regulatory threshold or compliance boundary.
- The decision variable changes a physical state such as mass, cost, or energy use.
- The final answer must distinguish certification/policy compliance from user-scenario performance.

## 4. Unsuitable conditions

- Problems where all variables are directly observed and no regulatory threshold is involved.
- Problems where policy recommendations are independent of model outputs.

## 5. Input

- Standard clauses or official constraints.
- Scenario parameters.
- Capacity, mass, cost, and energy-consumption assumptions.
- Lightweighting or technology-combination options.

## 6. Output

- Compliance margin.
- Capacity interval.
- Pareto or trade-off comparison.
- Policy or enterprise recommendation evidence chain.

## 7. Method or model framework

Build separate but connected submodels:

1. Regulatory threshold model.
2. Engineering coupling model.
3. Scenario performance model.
4. Multi-objective or Pareto comparison.
5. Robustness and sensitivity analysis.
6. Recommendation synthesis.

## 8. Strengths

- Avoids mixing certification energy consumption with user-scenario energy consumption.
- Makes assumptions visible.
- Allows recommendations to be traced back to both model outputs and source evidence.

## 9. Reusable parts

- Interface table between policy, mechanism, scenario, optimization, and recommendation stages.
- Distinction between compliance result and scenario result.
- Requirement that recommendations use both model output and cited evidence.

## 10. Non-reusable parts

- Specific GB 36980.1--2025 formulas.
- Specific EV battery capacity and lightweighting parameters.

## 11. Transferability

Medium-high. The interface pattern applies to energy, transportation, environmental policy, and engineering planning problems with threshold constraints.

## 12. Risk of blind imitation

Medium. Blind reuse may import irrelevant standards or assume scenario parameters as facts.

## 13. Recommended views

- `mechanism_view`
- `optimization_view`
- `validation_view`

## 14. Suitable previous and next modules

### Previous modules

- `domain-knowledge-analyst`
- `task-graph-classifier`

### Next modules

- `pipeline-pattern-matcher`
- `model-interface-auditor`
- `model-validity-auditor`

## 15. Reproduction suggestions

Record each interface as an input-output contract: variable source, assumption status, output file, figure/table usage, and paper conclusion supported.

## 16. Risks

- Mathematical risk: treating scenario outputs as regulatory compliance outputs.
- Data risk: undocumented scenario parameters.
- Evidence risk: policy recommendations not supported by model outputs.
- Writing risk: overclaiming conditional scenario conclusions.
