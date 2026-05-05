# Discretization and Boundary Checklist

Use this checklist before trusting event-window, geometry, collision, coverage, or visibility results.

## Fixed Baseline

- [ ] A fixed-parameter case is tested before optimization.
- [ ] Baseline output can be manually or independently checked.
- [ ] The baseline uses the same event detector as later optimization.

## Boundary Cases

- [ ] Obvious true cases are tested.
- [ ] Obvious false cases are tested.
- [ ] Near-boundary or tangent cases are tested.
- [ ] Region targets are not silently replaced by point targets unless justified.

## Discretization Sensitivity

- [ ] At least three resolution levels are compared.
- [ ] Start and end times are compared, not only total duration.
- [ ] The final resolution is justified.
- [ ] Runtime remains acceptable at the chosen resolution.

## Interval Logic

- [ ] Discontinuous intervals are allowed or disallowed according to the official task.
- [ ] Overlaps are merged correctly.
- [ ] Empty intervals and zero-length intervals are handled.

## Random or Heuristic Optimization

- [ ] Random seeds are fixed.
- [ ] Multiple runs or algorithm comparisons are used when risk is high.
- [ ] The result is described as numerical/heuristic if global optimality is not proven.
