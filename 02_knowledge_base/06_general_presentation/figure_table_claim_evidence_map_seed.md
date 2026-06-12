# Figure and Table Claim-Evidence Map Seed

- Created: 2026-05-26
- Source cases: WZU2026 A, CUMCM 2024 C, CUMCM 2023 B, CUMCM 2024 B.
- Purpose: seed a general presentation evidence map before any visualization Skill template proposal.
- Boundary: this is a knowledge-base reference, not a Skill update.

## 1. Required Map

Every final figure or table should be described with:

| Field | Meaning |
|---|---|
| artifact path | generated figure/table/workbook path |
| producing code | script or notebook that creates it |
| input data | source tables, raw data, or model outputs |
| purpose | why the paper needs it |
| supported conclusion | exact claim the artifact supports |
| paper location | section, subsection, or appendix position |
| risk | what could make the artifact misleading |

## 2. Seed Examples

| Source | Artifact type | Supported conclusion | Risk to record |
|---|---|---|---|
| WZU2026 A | Pareto and interval figures | conflicting objectives and scenario parameters support bounded capacity recommendations | Pareto plot may look like universal optimum if scenario boundary is omitted |
| WZU2026 A | sensitivity and robustness figures | parameter uncertainty changes conclusion confidence | robustness sampling is not real-world validation |
| CUMCM 2024 C | strategy heatmap and feasibility table | planting allocation is only meaningful after hard constraints pass | heatmap can hide infeasible rotation or template violations |
| CUMCM 2023 B | contour and route plot | route plan should be checked against overlap/leakage metrics | route图 without coordinate/audit table is decorative |
| CUMCM 2024 B | decision table | sampling and cost parameters determine strategy choice | decision table without parameter status overstates certainty |

## 3. Claim-Evidence Table Template

| Claim | Figure/table | Data source | Producing code | Boundary |
|---|---|---|---|---|
|  |  |  |  |  |

## 4. Completion Gate

Before this seed can support a `visualization-designer` template proposal, add at least:

1. one completed WZU project evidence map;
2. one CUMCM official-source result-template evidence map;
3. one failure example where a figure was rejected or revised because it did not support a conclusion.

## 4.1 Completed Seed Evidence

WZU2026 now has a project-level figure/table evidence map:

```text
04_projects/WZU2026_A_EV_Battery/09_audit/figure_table_claim_evidence_map_2026-05-26.md
```

This satisfies the first seed evidence item only as a project case. It still needs producing-script verification, paper-location mapping, and at least one rejected/revised figure example before any Skill template proposal.

## 5. Do-Not-Generalize

Do not promote any specific figure style, color scheme, chart type, or Nature-style layout as a mathematical modeling default. The reusable part is the claim-evidence contract.
