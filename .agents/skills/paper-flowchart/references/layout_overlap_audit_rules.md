# Layout Overlap Audit Rules

Use this reference before delivering any draw.io flowchart.

## Purpose

Flowcharts with crossed lines, overlapped edges, or edges running through nodes are not acceptable bottom drafts. These defects make the logic harder to read and signal that the figure was not visually reviewed.

## Required Mechanical Check

Run:

```bash
python .agents/skills/paper-flowchart/scripts/audit_drawio_layout.py <path-to-drawio>
```

The script fails on:

- edge-edge crossings;
- edge-edge overlapped segments;
- edge segments passing through unrelated non-container nodes.
- non-orthogonal diagonal segments in orthogonal flowcharts;
- excessive detours and over-bent edges that should be simplified or routed through an interface hub.

Also run the text audit when applicable:

```bash
python .agents/skills/paper-flowchart/scripts/audit_drawio_text.py <path-to-drawio> --required ... --forbidden ...
```

## Manual Review Still Required

The script approximates draw.io orthogonal routing when no explicit waypoints exist. It catches obvious low-level defects but cannot judge aesthetics. After the mechanical audit, still inspect:

- edge labels do not cover nodes or other labels;
- arrows enter nodes from sensible sides;
- long cross-page arrows are routed through open space;
- long cross-page arrows do not create unnecessary doglegs or backtracking;
- branch and merge points are visually intentional;
- local diagrams are not needed to remove clutter from the total chart.

## Layout Repair Rules

If the audit fails:

1. Add explicit waypoints to route long edges around modules.
2. Move modules so cross-question arrows travel through whitespace.
3. Split dense cross-links into a local-detail diagram.
4. Replace long module-internal cross-links with visible interface nodes or merge hubs.
5. Avoid diagonal segments in orthogonal flowcharts; add paired waypoints so every segment is horizontal or vertical.
6. Re-run the script until it reports zero findings before calling the source ready.

## Delivery Rule

Do not call a draw.io source a usable bottom draft if `audit_drawio_layout.py` reports findings. In the final answer or report, record whether the layout audit passed or list the remaining findings.
