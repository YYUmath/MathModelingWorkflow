---
card_id: HuaShuCup2026_C_predict_then_service_feasible_dispatch
source_material: project:HuaShuCup2026_C_CalcPowerCoordination
source_case: 02_knowledge_base/01_case_studies/HuaShuCup2026_C_compute_power_coordination_project_case.md
evidence_source: 07_tables/q1_feasibility/q1_validation_model_metrics.csv; 07_tables/q1_formal/q1_formal_forecast_metrics.csv; 07_tables/q1_formal/q1_formal_dispatch_metrics.csv
knowledge_type: model_module
task_tags: time_series_forecasting; task_scheduling; SLA; deadline; capacity
model_tags: gradient_boosting; rolling_features; two_stage_list_scheduling; feasibility_first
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

Forecasting and scheduling answer different questions. Forecasting estimates aggregate demand; it must not be used as a substitute for task-level feasibility. Construct the schedule in two stages:

```text
historical replay for inherited occupancy
-> final-window task scheduling with hard service rules
-> capacity and terminal-clearance audit
```

Real-time tasks are fixed at their arrival time when the problem states “arrive and start immediately”. Batch or training tasks may be moved only within their own feasible start set, defined by arrival, network latency, duration and latest completion time.

## Applicable Conditions

- Historical workload and final decision window coexist.
- Task types differ in latency or delay tolerance.
- Capacity is hourly and some work spans multiple hours.

## Unsuitable Conditions

- Forecast-only questions with no task-level service fields.
- Preemptive or stochastic online scheduling that requires recourse policies.

## Reusable Parts

1. Separate train/validation/test chronology; select the model only on validation data and refit on all pre-test observations.
2. Use type-balanced aggregate error when task classes have very different scales.
3. Replay past tasks before scheduling the final window so inherited occupancy is not lost.
4. Report hard-feasibility audits separately from forecast errors.

## Non-Reusable Parts

- Specific lag set, XGBoost parameters, WAPE value and 2406-hour endpoint.
- Any project-specific region capacity, PUE or latency threshold.

## Reproduction Suggestions

Run `05_code/run_q1_formal.py`; preserve the forecast-metric file, schedule-metric file and a per-region/per-hour capacity audit. In the paper, explain that prediction supports demand understanding while task records determine the final legal schedule.
