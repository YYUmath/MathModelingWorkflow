# Stage 6-13 Pressure Test Report

Project: `Mock2026_UrbanFlood_Stage1_5_PressureTest`

Date: 2026-05-28

Scope: This report audits the remaining workflow stages after Stage 1-5 for the synthetic urban flood problem. The goal is not to claim a valid real-city flood solution, but to test whether the workflow can move from route design to expert modeling, runnable code, figures, LaTeX paper draft, and final validity audit.

## 1. Execution Summary

| Item | Result |
|---|---|
| Runnable entrypoint | `05_code/run_all.py` |
| Run command | `python 05_code/run_all.py` from the project root |
| Main numerical outputs | `07_tables/baseline_risk_ranking.csv`, `07_tables/resource_allocation_plan.csv`, `07_tables/scenario_comparison.csv` |
| Main figures | `06_figures/ponding_depth_curves.png`, `06_figures/risk_ranking.png`, `06_figures/scenario_comparison.png` |
| Paper draft | `08_paper/urban_flood_pressure_test_draft.tex` and compiled PDF |
| Artifact manifest | `09_audit/artifact_manifest.csv` |
| Main outcome | Combination optimization reduces the synthetic residual risk index from 3.2834 to 2.2739, a 30.75% reduction, exceeding the greedy baseline reduction of 27.04%. |

## 2. Stage-by-Stage Test Effect

| Stage | Skill Route | Test Effect | Weakness Found | Checkpoint |
|---|---|---|---|---|
| Stage 6 Expert model design | `mechanism-modeling-expert`, `evaluation-modeling-expert`, `optimization-modeling-expert` | Successfully translated domain baseline into a water-balance model, risk indicator, and resource allocation model. The route did not collapse into generic TOPSIS or pure heuristic optimization. | Model is still a simplified lumped balance; no hydraulic network, slope, roughness, calibration, or sewer topology. | Accepted for pressure test |
| Stage 7 Internal handoff audit | `model-interface-auditor` as internal QC | Confirmed natural chain: rainfall and cell attributes -> ponding depth -> risk ranking -> resource effect -> scenario comparison. | The word “interface” should remain internal; paper language should use model fit, parameter transfer, result use, and evidence chain. | Accepted |
| Stage 8 Feasibility test | `model-feasibility-tester`, `code-reproduction-orchestrator` | Code ran end-to-end and produced consistent tables, figures, and manifest. Baseline, greedy, and optimized branches were compared. | Feasibility is numerical and structural only; it does not prove real hydrologic validity. Sensitivity tests are still limited. | Accepted with caution |
| Stage 9 Final route selection | `model-validity-auditor` | Chose the moderate route: water balance + risk index + discrete resource optimization. Rejected pure scoring and full hydrodynamic simulation for clear reasons. | The route needs real data calibration before use in a formal competition if the problem provides observed data. | Accepted |
| Stage 10 Formal results | `code-reproduction-orchestrator` | Produced reproducible outputs, run command, table paths, figure paths, and artifact manifest. | The manifest currently covers code artifacts but not every paper-level artifact; a full competition project should add a paper artifact manifest. | Accepted |
| Stage 11 Figure/table design | `visualization-designer` | Figures and tables support the required conclusions: depth process, risk ranking, scenario comparison. | Figure design is adequate for a draft, but could be more competition-polished with annotations for key peak values and decision thresholds. | Accepted |
| Stage 11.5 Visual evidence audit | `visualization-designer`, `model-validity-auditor` | Confirmed each figure/table has a supported conclusion, code source, and paper location. English figure labels were found and corrected to Chinese labels. | Remaining figures are still simple; an excellent final paper would add a route diagram and resource allocation schematic. | Accepted after revision |
| Stage 12 Paper draft | `chinese-paper-writer` | Generated a LaTeX draft with abstract, problem analysis, assumptions, formulas, solution, results, limitations, conclusion, and references. | Draft is intentionally compact; a real competition paper needs fuller problem restatement, sensitivity analysis, and appendix/code explanation. | Accepted for review |
| Stage 13 Final audit | `model-validity-auditor` | Clearly separated pressure-test validity from real-world validity. It did not overstate the synthetic results. | Stage 13 should force a “real-data readiness” subsection whenever a project uses synthetic or proxy data. | Accepted |

## 3. Stage 6-13 Quality Conclusions

The workflow passed the core pressure-test requirement: it can continue from Stage 5 into expert model design, runnable code, result review, figures, paper drafting, and final audit without losing traceability.

The strongest improvement from the new domain-modeling baseline is visible in Stage 6. The expert modeling stage did not choose a fashionable model first. It started from rainfall, runoff, drainage capacity, storage, and exposure, then selected formulas and algorithms that match those mechanisms.

The weakest part is calibration depth. Because the problem is synthetic, the route can only verify workflow consistency, not real hydrologic correctness. This is acceptable for the pressure test but should be made explicit in future competition projects.

## 4. Optimization Suggestions by Stage

| Stage | Optimization Suggestion |
|---|---|
| Stage 6 | Add a “professional formula source and calibration status” table to every expert model design. It should mark each formula as official-standard, textbook/literature, empirical assumption, or pressure-test assumption. |
| Stage 7 | Rename user-facing output from “interface audit” to “model chain consistency audit” during live competitions, while keeping the internal skill name unchanged. |
| Stage 8 | Add a mandatory mini-experiment table comparing baseline, moderate innovation, and high-risk options on task completion, realism, runtime, and presentation value. |
| Stage 9 | Add a “why not the most stable route” paragraph so the workflow does not default to conservative but mediocre solutions. |
| Stage 10 | Extend `artifact_manifest` to include paper figures, tables, LaTeX/PDF, and conclusion IDs, not just code outputs. |
| Stage 11 | Add a draft-to-final visualization ladder: draft diagnostic plot -> competition paper plot -> annotated decision plot. |
| Stage 11.5 | Require visual label language, unit, and conclusion support checks before paper drafting. |
| Stage 12 | Add a same-type excellent paper style checkpoint before final abstract writing. |
| Stage 13 | Add a “return route” matrix: tune parameters, replace algorithm, simplify model, or return to route selection. |

## 5. Next Workflow Fix Candidates

1. Add a reusable `paper_artifact_manifest_template.md` under `03_templates/competition_workflow/`.
2. Add a `real_data_readiness_checklist.md` to `model-validity-auditor/checklists/`.
3. Add a `formula_source_calibration_table.md` template to `professional-domain-modeling-expert/templates/`.
4. Add a `route_innovation_value_review.md` checklist to `modeling-idea-analyzer` or `pipeline-pattern-matcher`.
