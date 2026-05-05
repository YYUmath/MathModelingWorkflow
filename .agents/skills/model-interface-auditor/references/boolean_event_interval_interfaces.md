# Boolean Event Interval Interfaces

Use this reference when one model produces time-indexed states and the next model needs event durations, event windows, or interval unions.

## Interface Definition

The interface has three layers:

1. `state_at(t)`: computes all relevant object states at time `t`.
2. `event_bool(t)`: converts the state into a true/false event status.
3. `event_intervals`: converts the boolean status over time into valid intervals and interval-union length.

The optimization model should consume interval length or interval union, not raw state variables unless needed for constraints.

## Typical Uses

- Coverage or service windows.
- Visibility or obscuration windows.
- Safety or collision-risk windows.
- Connectivity or accessibility windows.
- Queue service availability intervals.

## Interface Checks

- Time origin is consistent across all state functions.
- Coordinate systems and units are consistent.
- The event definition matches the official objective.
- Multiple events are merged according to the official rule.
- Overlapping intervals are not double-counted.
- Boundary events are handled consistently.
- Decomposition does not change what the final interval means.

## Common Failure Modes

- A model computes good-looking trajectories but never connects them to the event objective.
- Multiple resource durations are summed even when windows overlap.
- Event status is defined for a point target while the official target is a region.
- Different subproblems use incompatible versions of the event definition.
- A final assignment model uses a proxy benefit that is not audited against the original interval objective.

## Minimal Audit Question

Can every final conclusion be traced through:

state variables -> event judgment -> interval construction -> objective value -> deliverable field?

If not, the model chain has an interface gap.
