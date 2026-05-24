# Model Misuse Warnings

Use this file to identify routes that should be rejected or weakened.

## Common Misuses

| Misuse | Warning sign | Safer action |
|---|---|---|
| Model-first thinking | Method chosen before task/output is clear | Return to task graph |
| Decorative stacking | A model result is never used later | Remove or connect through interface |
| Blind imitation | Excellent-paper method copied without matching data or constraints | Mark as non-transferable |
| Unverified domain mechanism | Formula uses invented parameters | Convert to assumption or scenario |
| Over-complex optimization | Many objectives but no decision meaning | Simplify objective or use Pareto explanation |
| Unvalidated prediction | Forecast used as fact | Add error, interval, or scenario analysis |
| Arbitrary evaluation weights | Weights chosen for desired ranking | Add sensitivity or transparent rationale |
| Simulation theater | Simulation rules are arbitrary | Validate rules or downgrade claim |
| Graph without relationship | Nodes/edges are convenient but meaningless | Use tabular or spatial model instead |
| Claim beyond evidence | Recommendation exceeds results | Weaken conclusion |

## Mandatory Rejection Reasons

Reject or downgrade a route when:

1. Required data cannot be obtained or defensibly assumed.
2. The model output does not answer the problem.
3. The route cannot be explained in the paper.
4. The route cannot be minimally tested.
5. The result cannot support the claimed conclusion.
