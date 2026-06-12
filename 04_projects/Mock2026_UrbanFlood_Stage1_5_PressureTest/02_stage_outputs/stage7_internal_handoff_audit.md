# Stage 7 Internal Handoff Audit

Skill: `model-interface-auditor`

## 1. Overall Judgment

Decision: Accepted with monitoring.

The model chain is coherent: Q2 produces physical hazard metrics, Q1 converts hazard and exposure into risk, Q3 uses risk and mechanism outputs for resource allocation, and Q4 compares response scenarios.

## 2. Internal Handoff Table

| Previous stage | Output | Next stage | Input use | Handoff quality | Problem | Revision |
|---|---|---|---|---|---|---|
| Q2 mechanism | `max_ponding_depth_m`, `ponding_duration_h`, `peak_time_min` | Q1 risk | Hazard indicators | Strong | Weight sensitivity still needed | Add sensitivity in Stage 8 |
| Q1 risk | `risk_index`, `risk_grade` | Q3 optimization | Objective priority and candidate ordering | Strong | Grade thresholds synthetic | Mark as illustrative |
| Q2 mechanism with mobile pumps | Residual depth/risk after pump assignment | Q3 optimization | Pump effect calculation | Medium | Simplified pump effect ignores hydraulic backwater | Keep as synthetic limitation |
| Q3 allocation | Pump/barrier/team assignment | Q4 scenario | Scenario response plan | Strong | Barrier/team effects are assumed | Add reasonableness caveat |
| Q4 scenario | residual risk and reduction | Paper conclusion | Final recommendation evidence | Strong | Metric is synthetic index | Avoid real-city overclaim |

## 3. Decorative Model Check

No model is decorative in the selected chain.

- Q2 is necessary because Q1 and Q3 need physical hazard metrics.
- Q1 is necessary because Q3 needs risk priorities and Q4 needs comparable metrics.
- Q3 is necessary because resource limits require a decision rule.
- Q4 is necessary because the final deliverable asks for scenario comparison and recommendation.

## 4. Main Handoff Risks

1. The risk index weights may control Q3 too strongly.
2. Barrier and traffic-control effects are synthetic assumptions.
3. Independent-cell water balance ignores downstream hydraulic coupling.

## Stage 7 Checkpoint

Decision: Accepted.

Reason: The handoff chain is coherent enough for feasibility and code testing, with limitations recorded.
