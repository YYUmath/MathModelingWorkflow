# Event-Window Interface Checklist

Use this checklist for models where the objective or conclusion depends on event duration, valid time windows, or interval unions.

## State Interface

- [ ] All modules use the same time origin.
- [ ] All modules use the same coordinate system and units.
- [ ] State variables passed between modules are explicitly named.
- [ ] Decision variables that affect state trajectories are recorded.

## Event Judgment

- [ ] The event definition directly matches the official requirement.
- [ ] The event is judged using the correct target object or region, not an unsupported simplification.
- [ ] Boundary cases are defined consistently.
- [ ] Event status can be reproduced from model outputs.

## Interval Construction

- [ ] Start and end times of valid intervals are defined.
- [ ] Multiple valid intervals are allowed if the official problem allows discontinuity.
- [ ] Overlapping intervals are merged before total duration is computed.
- [ ] Short intervals near boundaries are not likely to be missed by coarse sampling.

## Resource Expansion

- [ ] Single-resource outputs feed naturally into multi-resource models.
- [ ] Multi-resource benefits are not double-counted.
- [ ] Assignment or decomposition uses an interface that still reflects the original objective.
- [ ] The final merged result has the same meaning as the official objective.

## Deliverable Interface

- [ ] Final strategy variables map to required output fields.
- [ ] Units, angle conventions, IDs, and row meanings match official templates.
- [ ] Missing external result files or unverifiable artifacts are marked as limitations.
