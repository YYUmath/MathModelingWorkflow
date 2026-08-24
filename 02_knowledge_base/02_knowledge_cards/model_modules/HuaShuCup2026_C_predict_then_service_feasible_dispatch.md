---
card_id: HuaShuCup2026_C_predict_then_service_feasible_dispatch
source_material: project:HuaShuCup2026_C_CalcPowerCoordination
source_case: 02_knowledge_base/01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md
evidence_source: 07_tables/q1_feasibility/q1_validation_model_metrics.csv; 07_tables/q1_formal/q1_formal_forecast_metrics.csv; 07_tables/q1_formal/q1_formal_dispatch_metrics.csv; 09_audit/judge_feedback_workflow_training_audit_20260824.md
knowledge_type: model_module
task_tags: time_series_forecasting; task_scheduling; SLA; deadline; capacity
model_tags: gradient_boosting; rolling_features; two_stage_list_scheduling; feasibility_first; version_lock
data_tags: hourly_arrivals; task_type; region; GPU_demand; latency; latest_finish; PUE
domain_tags: data_center; AI_compute; resource_scheduling
recommended_views: prediction_view; optimization_view; validation_view; writing_view
pipeline_position: forecast_to_feasible_dispatch
input_type: historical hourly arrivals and task-level service/resource fields
output_type: forecast evaluation plus an SLA- and capacity-feasible task schedule
transferability: medium-high
risk_of_blind_imitation: medium
---

# Predict Then Service-Feasible Dispatch

## Core Reusable Experience

Forecasting and scheduling answer different questions. Forecasting estimates aggregate demand; it must not substitute for task-level feasibility.

```text
historical replay for inherited occupancy
-> final-window task scheduling with hard service rules
-> capacity and terminal-clearance audit
```

Real-time tasks are fixed at arrival when required. Flexible tasks may move only inside a start set defined by arrival, latency, duration, capacity and latest completion.

## Applicable Conditions

- Historical workload and a final decision window coexist.
- Task types differ in latency or delay tolerance.
- Capacity is hourly and some tasks span multiple hours.

## Unsuitable Conditions

- Forecast-only questions without task-level service fields.
- Preemptive or stochastic online scheduling requiring recourse policies.

## Reusable Parts

1. Use chronological train/validation/test splits and select only on validation data.
2. Compare the main model with seasonal-naive and simple linear baselines.
3. Report total, task-type, region and high-demand-period error plus residual bias.
4. Judge whether the remaining error is acceptable for the stated downstream use.
5. Replay inherited occupancy before final-window scheduling.
6. Report hard-feasibility audits separately from forecast errors.
7. Lock every paper number to a final result artifact. Here the submitted paper reported 31.69%, while the later formal table reported 28.53%; a manuscript must identify one selected run and never mix versions.

## Input And Output Contract

| Input | Output | Audit |
|---|---|---|
| hourly aggregate arrivals | model comparison and forecast | chronology, baseline, error decomposition |
| task records and inherited occupancy | legal schedule | SLA, deadline, GPU/IT/facility capacity |
| final result artifact | paper metric | path/hash and version lock |

## Non-Reusable Parts

- Specific lags, XGBoost parameters, WAPE/MWAPE and the 2406-hour endpoint.
- Project-specific capacities, PUE and latency thresholds.

## Blind-Imitation Risk

“Best among candidates” does not mean “accurate enough”. Judge feedback in this case explicitly praised the process while criticizing prediction accuracy.

## Reproduction Suggestions

Run `05_code/run_q1_formal.py`; preserve baseline comparisons, residual diagnostics, forecast metrics, schedule metrics and region-hour capacity audits. State clearly whether downstream scheduling consumes forecasts or task records.
