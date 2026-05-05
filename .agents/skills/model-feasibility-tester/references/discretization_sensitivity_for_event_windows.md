# Discretization Sensitivity for Event Windows

Use this reference when testing a continuous-time or continuous-space model whose output depends on detecting event start and end times.

## Why It Matters

Event-window objectives can be sensitive to sampling resolution, boundary handling, and numerical search settings. A model can appear feasible while missing short valid intervals or double-counting overlapping intervals.

## What to Test

- Time step or search tolerance.
- Spatial sampling density for regions or boundaries.
- Boundary cases where the event is just true or just false.
- Interval union implementation.
- Random optimizer stability if the search is stochastic.

## Minimal Experiment Design

1. Build a fixed-parameter baseline case.
2. Run the event detector at coarse, medium, and fine settings.
3. Compare total event duration and start/end times.
4. Test interval union on artificial intervals with known overlap.
5. If using random optimization, fix seeds and repeat several runs.

## Warning Signs

- Objective value changes substantially with small resolution changes.
- Start/end times jump without explanation.
- Short intervals disappear under coarse sampling.
- Multiple resources improve the result only because overlapping intervals were summed.
- The optimizer finds different strategies with similar settings and no stability discussion.

## Reporting

Report the chosen numerical setting, the sensitivity range, the resulting objective values, and the reason the setting is adequate for the paper's conclusion.
