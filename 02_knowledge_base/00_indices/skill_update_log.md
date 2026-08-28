# Skill Update Log

This file records all updates to Codex Skills in this repository.

Each update should be traceable to:

1. Source paper or competition project.
2. Case study.
3. Knowledge cards.
4. Reason for updating.
5. Files changed.
6. Human approval.

## Record format

### Update ID:

- Date:
- Source paper or project:
- Related case study:
- Related knowledge cards:
- Target Skill:
- Changed files:
- Update type:
  - SKILL.md main instruction update
  - references update
  - templates update
  - checklists update
  - scripts update
  - new Skill creation
- Reason:
- Risk:
- Human approval:
- Git commit:

### Update ID: 2026-05-13-official-source-training-and-abstract-style

- Date: 2026-05-13
- Source paper or project: repository workflow redesign requested by user after moving training to online official sources
- Related case study: none
- Related knowledge cards: none
- Target Skill: `chinese-paper-writer`; `research-paper-writing`; repository-level `AGENTS.md`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/references/competition_abstract_writing.md`
  - `.agents/skills/chinese-paper-writer/templates/abstract_after_fullpaper.md`
  - `.agents/skills/chinese-paper-writer/checklists/abstract_competition_style_checklist.md`
  - `.agents/skills/research-paper-writing/SKILL.md`
  - `02_knowledge_base/07_official_guidance/README.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - SKILL.md main instruction update
  - references update
  - templates update
  - checklists update
- Reason: training inputs now include online official sources and official post-contest guidance, while abstract and presentation training must adapt `research-paper-writing`, `nature-polishing`, and `nature-figure` ideas to Chinese mathematical modeling competition style.
- Risk: official guidance must be verified as official; unofficial reposts or discussion posts must not be treated as training evidence.
- Human approval: user requested update in this thread.
- Git commit: pending

### Update ID: 2026-05-16-modeling-idea-analyzer-route-integration

- Date: 2026-05-16
- Source paper or project: user-provided external-project synthesis plan based on public mathematical-modeling and research-agent repositories
- Related case study: none
- Related knowledge cards: none
- Target Skill: `modeling-idea-analyzer`; `task-graph-classifier`; `pipeline-pattern-matcher`; repository-level `AGENTS.md`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/modeling-idea-analyzer/SKILL.md`
  - `.agents/skills/modeling-idea-analyzer/references/modeling_problem_taxonomy.md`
  - `.agents/skills/modeling-idea-analyzer/references/modeling_schema_library.md`
  - `.agents/skills/modeling-idea-analyzer/references/model_selection_rules.md`
  - `.agents/skills/modeling-idea-analyzer/references/model_misuse_warnings.md`
  - `.agents/skills/modeling-idea-analyzer/references/route_comparison_rules.md`
  - `.agents/skills/modeling-idea-analyzer/templates/modeling_idea_report_template.md`
  - `.agents/skills/modeling-idea-analyzer/templates/route_comparison_table.md`
  - `.agents/skills/modeling-idea-analyzer/checklists/modeling_idea_checklist.md`
  - `.agents/skills/modeling-idea-analyzer/checklists/model_route_risk_checklist.md`
  - `.agents/skills/task-graph-classifier/SKILL.md`
  - `.agents/skills/pipeline-pattern-matcher/SKILL.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - new Skill creation
  - SKILL.md main instruction update
  - references update
  - templates update
  - checklists update
- Reason: add a dedicated modeling-idea analysis layer between task decomposition/domain analysis and full pipeline matching, using external agent projects only as design references for schema retrieval, route comparison, verification gates, and risk filtering.
- Risk: public GitHub agent projects are not official competition evidence; their ideas must not override official source training, problem-specific reasoning, or feasibility testing.
- Human approval: user approved continuing route integration in this thread.
- Git commit: pending

### Update ID: 2026-05-16-workflow-logic-polish

- Date: 2026-05-16
- Source paper or project: repository workflow consistency review requested by user
- Related case study: none
- Related knowledge cards: none
- Target Skill: `case-study-analyzer`; `knowledge-card-builder`; `code-reproduction-orchestrator`; `skill-evolution-manager`; `task-graph-classifier`; `nature-figure`; repository-level `AGENTS.md`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/case-study-analyzer/SKILL.md`
  - `.agents/skills/knowledge-card-builder/SKILL.md`
  - `.agents/skills/code-reproduction-orchestrator/SKILL.md`
  - `.agents/skills/skill-evolution-manager/SKILL.md`
  - `.agents/skills/task-graph-classifier/SKILL.md`
  - `.agents/skills/nature-figure/SKILL.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - SKILL.md main instruction update
  - checklists update
- Reason: align legacy "excellent paper" wording with the official-source training system, make modeling-idea analysis a required competition completion artifact, clarify where presentation and writing patterns should be stored, and normalize `nature-figure` metadata parsing.
- Risk: wording changes should not weaken the requirement to analyze official excellent papers with original problem statements whenever available.
- Human approval: user approved small corrections in this thread.
- Git commit: pending

### Update ID: 2026-05-17-cumcm-2024-a-lightweight-skill-support-update

- Date: 2026-05-17
- Source paper or project: CUMCM 2024 A official problem statement, A163 official excellent paper display, and official post-contest guidance
- Related case study: `02_knowledge_base/01_case_studies/CUMCM_2024_A_case_study.md`
- Related knowledge cards:
  - `CUMCM_2024_A_sequential_path_constraint_chain`
  - `CUMCM_2024_A_spiral_position_velocity_iteration`
  - `CUMCM_2024_A_collision_detection_as_feasibility_gate`
  - `CUMCM_2024_A_path_segment_handoff_interface`
  - `CUMCM_2024_A_after_body_abstract_model_chain`
- Target Skill: `modeling-idea-analyzer`; `model-interface-auditor`; `model-validity-auditor`; `chinese-paper-writer`
- Changed files:
  - `.agents/skills/modeling-idea-analyzer/references/modeling_schema_library.md`
  - `.agents/skills/model-interface-auditor/references/state_generator_to_feasibility_gate_interface.md`
  - `.agents/skills/model-validity-auditor/checklists/required_result_artifact_consistency_checklist.md`
  - `.agents/skills/chinese-paper-writer/references/competition_abstract_writing.md`
  - `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_A_skill_evolution.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - references update
  - checklists update
- Reason: store the reusable lessons from the first completed official-source training sample in support-layer files without changing any `SKILL.md` core behavior.
- Risk: evidence count is still one; do not promote the linked rigid-body path pattern, selected collision simplification, or two-arc turning path into stable skill rules until repeated official cases support them.
- Human approval: user approved this lightweight update in the thread.
- Git commit: pending

### Update ID: 2026-05-23-external-skill-integrator

- Date: 2026-05-23
- Source paper or project: user-approved repository skill architecture discussion about absorbing external skills
- Related case study: none
- Related knowledge cards: none
- Target Skill: `external-skill-integrator`
- Changed files:
  - `.agents/skills/external-skill-integrator/SKILL.md`
  - `.agents/skills/external-skill-integrator/references/integration_decision_rules.md`
  - `.agents/skills/external-skill-integrator/templates/external_skill_integration_matrix.md`
  - `.agents/skills/external-skill-integrator/checklists/external_skill_compatibility_checklist.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - new Skill creation
  - references update
  - templates update
  - checklists update
- Reason: create a reusable decision workflow for integrating external, plugin, GitHub, public-repo, and third-party skills into the mathematical modeling repository without default demotion. The new skill evaluates whether an external skill should become a project skill, be adopted with guardrails, merge into an existing skill, move to support layers, remain external, or be rejected.
- Risk: future users may over-adopt attractive external workflows. The compatibility checklist and decision rules require checking mathematical modeling order, evidence traceability, reproducibility, Git boundaries, and live competition compliance before integration.
- Human approval: user explicitly approved turning this principle into a reusable skill in this thread.
- Git commit: pending

### Update ID: 2026-05-23-github-collaboration-layer

- Date: 2026-05-23
- Source paper or project: integrated GitHub plugin skills from `C:\Users\ycy78\.codex\plugins\cache\openai-curated\github\6188456f\skills`
- Related case study: none
- Related knowledge cards: none
- Target Skill: `github-collaboration-orchestrator`; `github-pr-review-handler`; `github-ci-debugger`; `git-publish-orchestrator`
- Changed files:
  - `.agents/skills/github-collaboration-orchestrator/SKILL.md`
  - `.agents/skills/github-collaboration-orchestrator/references/project_github_routing_rules.md`
  - `.agents/skills/github-collaboration-orchestrator/checklists/github_context_resolution_checklist.md`
  - `.agents/skills/github-pr-review-handler/SKILL.md`
  - `.agents/skills/github-pr-review-handler/checklists/pr_review_comment_triage_checklist.md`
  - `.agents/skills/github-pr-review-handler/templates/pr_review_resolution_summary.md`
  - `.agents/skills/github-ci-debugger/SKILL.md`
  - `.agents/skills/github-ci-debugger/references/ci_failure_modeling_boundary.md`
  - `.agents/skills/github-ci-debugger/templates/ci_failure_report_template.md`
  - `.agents/skills/git-publish-orchestrator/SKILL.md`
  - `.agents/skills/git-publish-orchestrator/checklists/git_submission_boundary_checklist.md`
  - `.agents/skills/git-publish-orchestrator/templates/pr_publish_scope_template.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - new Skill creation
  - references update
  - templates update
  - checklists update
- Reason: absorb the external GitHub skills as a first-class engineering collaboration layer instead of demoting them by default. The project versions preserve repository/PR triage, PR review handling, CI debugging, and branch-to-PR publication workflows, while adding mathematical modeling routing, evidence traceability, live competition restrictions, and Git submission boundary rules.
- Risk: GitHub collaboration signals may be mistaken for modeling evidence or final validity. The new skills explicitly route mathematical, reproducibility, artifact, figure, and paper issues back to the relevant project modeling skills.
- Human approval: user approved the principle that external skills should be adopted when their core capability can become stable project capability.
- Git commit: pending

### Update ID: 2026-05-23-skill-framework-consistency-fix

- Date: 2026-05-23
- Source paper or project: repository skill framework audit requested by user
- Related case study: none
- Related knowledge cards: none
- Target Skill: repository-level `AGENTS.md`; `visualization-designer`; `model-feasibility-tester`; `ai-disclosure-recorder`; `code-reproduction-orchestrator`; `research-paper-writing`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/visualization-designer/SKILL.md`
  - `.agents/skills/model-feasibility-tester/SKILL.md`
  - `.agents/skills/ai-disclosure-recorder/SKILL.md`
  - `.agents/skills/code-reproduction-orchestrator/SKILL.md`
  - `.agents/skills/research-paper-writing/SKILL.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - SKILL.md boundary clarification
  - repository workflow clarification
- Reason: align the newly added GitHub collaboration layer and external-skill integration layer with the repository root workflow, fix project-first output path inconsistencies, clarify that `code-reproduction-orchestrator` future support files are candidates rather than existing references, and improve `research-paper-writing` trigger wording.
- Risk: these are framework consistency edits, not new modeling rules. Future work should still avoid expanding `SKILL.md` unless the core reasoning order or major scope changes.
- Human approval: user asked to continue with the framework fixes after the overall skill audit.
- Git commit: pending

### Update ID: 2026-05-23-nature-foundation-localization

- Date: 2026-05-23
- Source paper or project: user-approved framework decision to use `nature-figure` and `nature-polishing` as mature foundations while keeping mathematical modeling task gates
- Related case study: none
- Related knowledge cards: none
- Target Skill: repository-level `AGENTS.md`; `visualization-designer`; `chinese-paper-writer`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/visualization-designer/SKILL.md`
  - `.agents/skills/visualization-designer/references/nature_figure_localization.md`
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/references/nature_polishing_localization.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - SKILL.md boundary clarification
  - references update
  - repository workflow clarification
- Reason: formalize the "foundation plus local competition gate" pattern. `nature-figure` becomes the high-quality figure foundation for evidence logic, layout, export, and QA, filtered through `visualization-designer`; `nature-polishing` becomes the high-quality writing foundation for argument structure, paragraph logic, hedging, and academic expression, filtered through `chinese-paper-writer`.
- Risk: Nature-style quality may still be over-applied to competition papers. The new localization references require conclusion support, Chinese mathematical modeling conventions, reproducibility, project output paths, and no unsupported novelty or performance claims.
- Human approval: user approved this direction in the thread.
- Git commit: pending
### Update ID: 2026-05-25-candidate-maturity-gate-and-2022c-validation

- Date: 2026-05-25
- Source paper or project: CUMCM 2022 C official-source case study and first-pass mock judging
- Related case study: `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md`
- Related knowledge cards:
  - `CUMCM_2022_C_compositional_validity_clr_preprocessing`
  - `CUMCM_2022_C_classification_to_unknown_identification_interface`
  - `CUMCM_2022_C_variable_selection_subclass_clustering`
  - `CUMCM_2022_C_compositional_correlation_warning`
  - `CUMCM_2022_C_classification_clustering_sensitivity_validation`
- Target Skill: none
- Changed files:
  - `03_templates/competition_workflow/routing/candidate_maturity_gate.md`
  - `03_templates/competition_workflow/README.md`
  - `02_knowledge_base/00_indices/pipeline_candidate_maturity_review.md`
  - `05_scripts/reproduce_cumcm_2022_c_minimal.py`
  - `02_knowledge_base/03_pipeline_patterns/compositional_data_weathering_classification_pipeline.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - routing template addition
  - pipeline maturity review
  - minimal reproduction script addition
  - pipeline maturity update from `candidate` to `validated_reference`
- Reason: create a conservative exit path for candidate patterns and validate the CUMCM 2022 C compositional-data pipeline with a runnable baseline workflow using the official attachment. The run produces data audit, CLR zero-handling, baseline classification, unknown prediction, clustering summary, association summary, artifact manifest, and a boundary-aware reproduction report.
- Risk: the baseline achieves perfect cross-validation on the available small dataset, but this is treated only as a separability signal. It is not a reproduction of C155's exact thresholds, clustering labels, grey relational matrix, or sensitivity intervals, and it does not justify a `SKILL.md` update.
- Human approval: user approved following this candidate-resolution direction and explicitly allowed installing `scikit-learn`.
- Git commit: pending

### Update ID: 2026-06-11-paper-flowchart-paper-native-presentation

- Date: 2026-06-11
- Source:
  - Visual comparison of official displayed excellent-paper figures from C038, C228, A0165, B159, and B030.
  - C038 compact-v2 and paper-native-v3 pressure test.
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/references/excellent_paper_presentation_rules.md`
  - `.agents/skills/paper-flowchart/checklists/final_flowchart_audit.md`
  - `06_outputs/figures/official_flowchart_pattern_study/excellent_paper_presentation_study.md`
  - `06_outputs/figures/official_flowchart_pattern_study/C038_new_method_test/C038-paper-native-v3.drawio`
- Update type:
  - paper-native presentation gate
  - poster/dashboard element rejection
  - manuscript-placement-aware content compression
- Rule:
  - Treat a final paper flowchart as an embedded argument figure, not a standalone summary poster.
  - Use an external caption; remove unjustified internal titles, common-data banners, KPI result cards, and final-conclusion banners.
  - Give each figure one reading role and retain only relations needed to understand that role.
- Verification:
  - C038 paper-native v3 XML parse passed.
  - Layout audit: `nodes=18 edges=15 findings=0`.
  - Text audit passed required model-evolution and cross-question relation checks.
  - PNG export and visual review confirmed no crossing, overlap, or clipping.
- Risk: official excellent-paper figures vary by problem and author; these are recurring presentation choices, not a mandatory organizer template.
- Human approval: user requested learning and optimizing according to excellent-paper presentation.
- Git commit: pending

### Update ID: 2026-06-11-paper-flowchart-c038-role-prototype-pressure-test

- Date: 2026-06-11
- Source paper or project:
  - Official displayed excellent paper CUMCM 2024 C C038.
- Target Skill: `paper-flowchart`
- Test type:
  - real draw.io pressure test after figure-role and layout-prototype optimization
  - `whole-paper synopsis + baseline-with-extensions`
- Outputs:
  - `06_outputs/figures/official_flowchart_pattern_study/C038_new_method_test/final-flow-outline.md`
  - `06_outputs/figures/official_flowchart_pattern_study/C038_new_method_test/C038-baseline-extensions-total.drawio`
  - `06_outputs/figures/official_flowchart_pattern_study/C038_new_method_test/C038-baseline-extensions-total.png`
  - `06_outputs/figures/official_flowchart_pattern_study/C038_new_method_test/C038-paper-compact-v2.drawio`
  - `06_outputs/figures/official_flowchart_pattern_study/C038_new_method_test/C038-paper-compact-v2.png`
  - `06_outputs/figures/official_flowchart_pattern_study/C038_new_method_test/comparison_and_audit_report.md`
- Result:
  - removed large question-number panels;
  - made deterministic model, CVaR extension, and correlation-constraint extension the L1 spine;
  - placed model-changing relations, solvers, evidence, and validation at lower visual levels;
  - layout audit: `nodes=26 edges=20 findings=0`;
  - required/forbidden text audit: pass;
  - XML parse and PNG export: pass.
- Remaining risk:
  - vertical height and secondary-label readability still require testing inside an actual paper template.
  - paper-facing compact v2 resolves the main height problem; final template placement remains necessary.
- Human approval:
  - user requested selecting one excellent paper for testing.
- Git commit: pending

### Update ID: 2026-06-10-question-level-persuasive-evidence-package

- Date: 2026-06-10
- Source:
  - Human review requirement for formal competition writing.
- Target layer:
  - `chinese-paper-writer`
  - `visualization-designer`
  - live competition workflow
  - AGENTS Stage 12 writing rules
- Changed files:
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/templates/question_section_review_packet.md`
  - `.agents/skills/chinese-paper-writer/templates/question_evidence_package_template.md`
  - `.agents/skills/chinese-paper-writer/checklists/question_section_human_review_checklist.md`
  - `.agents/skills/visualization-designer/SKILL.md`
  - `AGENTS.md`
  - `03_templates/competition_workflow/workflow_modes/live_competition_mode.md`
- Update type:
  - mandatory persuasive question-level evidence package
- Rule:
  - each question must be reviewed together with its analysis process, necessary explanatory figures, core result and audit tables, written interpretation, and claim-evidence map;
  - formula-only, prose-only, decorative, unexplained, or non-reproducible evidence packages cannot pass review.
- Human approval:
  - user explicitly requested richer, clearer, persuasive, and logically self-consistent formal competition outputs.
- Git commit: pending

### Update ID: 2026-06-10-chinese-paper-writer-fixed-abstract-structure

- Date: 2026-06-10
- Source:
  - User decision after cross-type abstract testing
  - Local official excellent-paper samples from CUMCM 2022 A/B/C, 2023 A/B/C, and 2024 A/B/C
- Target Skill: `chinese-paper-writer`
- Changed files:
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/references/competition_abstract_writing.md`
  - `.agents/skills/chinese-paper-writer/references/excellent_abstract_style_patterns.md`
  - `.agents/skills/chinese-paper-writer/templates/abstract_after_fullpaper.md`
  - `.agents/skills/chinese-paper-writer/checklists/abstract_competition_style_checklist.md`
  - `02_knowledge_base/06_general_presentation/abstract_function_cross_type_benchmark_2026-06-10.md`
  - `02_knowledge_base/06_general_presentation/abstract_function_benchmark_cases.md`
- Update type:
  - fixed competition abstract surface structure
  - top-level-question paragraph rule
  - subquestion and branch compression rule
- Rule:
  - Always use `overall opening + one paragraph for each top-level question + optional final validation/conclusion paragraph`.
  - Subquestions, parallel branches, shared models, preprocessing, and scenario differences remain inside the corresponding top-level question paragraph.
- Reason: the user explicitly selected a fixed, easy-to-review competition abstract format and requested that topology differences no longer change the paragraph structure.
- Evidence count: nine local official excellent-paper samples used as pressure tests; user decision controls the final surface-format rule.
- Human approval: user explicitly requested this fixed format.
- Git commit: pending

### Update ID: 2026-06-11-chinese-paper-writer-abstract-reasoning-rhythm

- Date: 2026-06-11
- Source:
  - User review that the first CUMCM 2024 C test abstract was too short and did not clearly explain each question's modeling and solution logic
  - Comparison with the official excellent-paper abstract and full正文 of CUMCM 2024 C C038
- Target Skill: `chinese-paper-writer`
- Changed files:
  - `.agents/skills/chinese-paper-writer/references/excellent_abstract_style_patterns.md`
  - `.agents/skills/chinese-paper-writer/checklists/abstract_competition_style_checklist.md`
  - `02_knowledge_base/06_general_presentation/abstract_writing_excellent_paper_live_test_2026-06-10.md`
- Update type:
  - question-paragraph reasoning-rhythm gate
  - explicit modeling-basis, construction, solution, and result-interpretation requirement
- Rule:
  - A substantial question paragraph must not be reduced to `model name + result`.
  - Use necessary transition words to expose real progression from modeling basis to construction, solution, and result interpretation.
- Reason: the shorter test draft preserved the fixed structure but lost too much of the reasoning process compared with excellent-paper abstract writing.
- Human approval: user explicitly requested relearning excellent-paper style and clarifying every question's modeling and solution logic.
- Git commit: pending

### Update ID: 2026-06-10-optimization-paper-consolidated-formulation-and-analysis

- Date: 2026-06-10
- Source:
  - Human comparison against an official excellent-paper optimization-model section.
- Target layer:
  - `chinese-paper-writer`
  - `optimization-modeling-expert`
  - AGENTS Stage 12 writing rules
- Changed files:
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/templates/optimization_model_section_template.md`
  - `.agents/skills/chinese-paper-writer/checklists/question_section_human_review_checklist.md`
  - `.agents/skills/optimization-modeling-expert/SKILL.md`
  - `AGENTS.md`
- Update type:
  - mandatory consolidated optimization formulation and model-analysis gate
- Rule:
  - optimization model writing order is decision variables, constraints, objective function, consolidated formulation, model analysis, then solution;
  - every optimization problem must show a consolidated `max/min + s.t.` formulation;
  - model analysis must explain type, coupling, constraint roles, computational difficulty, solver selection, and validation.
- Human approval:
  - user explicitly requested this writing standard.
- Git commit: pending

### Update ID: 2026-06-10-paper-flowchart-role-layout-hierarchy

- Date: 2026-06-10
- Source paper or project:
  - Official-source flowchart pattern study using C038 whole-paper/question figures, C228 model-interface figure, A0165 algorithm loop, and official post-contest guidance.
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/references/figure_role_and_layout_prototypes.md`
  - `.agents/skills/paper-flowchart/references/visual_hierarchy_and_paper_width_rules.md`
  - `.agents/skills/paper-flowchart/references/manuscript_logic_topology_rules.md`
  - `.agents/skills/paper-flowchart/references/question_block_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/template_quality_rules.md`
  - `.agents/skills/paper-flowchart/references/excellent_paper_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/templates/final-flow-outline-template.md`
  - `.agents/skills/paper-flowchart/templates/template_index.md`
  - `.agents/skills/paper-flowchart/checklists/final_flowchart_audit.md`
  - `06_outputs/figures/official_flowchart_pattern_study/paper_flowchart_optimization_validation.md`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/CUMCM_2023_C_local-interface-demand-pricing.drawio`
- Update type:
  - figure-role selection gate
  - topology-based layout prototypes
  - L1-L4 visual hierarchy and paper-width review
  - question-block formal-layout deprecation
- Reason: current drafts were logically usable but visually flat and structurally repetitive; official-source samples show that whole-paper synopsis, question structure, model-interface systems, and algorithm loops require different figure roles and visual grammars.
- Verification:
  - C038 selects `whole-paper synopsis + baseline-with-extensions`.
  - C228 selects `model-interface system + model-interface-system`.
  - A0165 selects `algorithm loop + algorithm-loop`.
  - Static checks confirm the Skill, outline template, template index, and audit checklist contain the new gates.
  - C228 model-interface sample edge was relabeled and rerouted after the layout audit detected an edge-through-node defect; repaired result: `nodes=8 edges=6 findings=0`.
- Risk: the new decision logic still requires rendered draw.io pressure tests before being treated as visually stable.
- Human approval: user requested optimization after reviewing the official-source pattern study.
- Git commit: pending

### Update ID: 2026-06-08-question-level-paper-writing-review-gate

- Date: 2026-06-08
- Source:
  - User requirement: before forming the first draft, important paper sections should be reviewed manually; write Q1 sections first, insert them after approval, then continue to Q2 and later questions.
- Target layer:
  - `chinese-paper-writer`
  - live competition workflow
  - AGENTS Stage 12 writing rules
- Changed files:
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/templates/competition_paper_first_draft_outline.md`
  - `.agents/skills/chinese-paper-writer/templates/question_section_review_packet.md`
  - `.agents/skills/chinese-paper-writer/checklists/question_section_human_review_checklist.md`
  - `AGENTS.md`
  - `03_templates/competition_workflow/workflow_modes/live_competition_mode.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - question-level writing checkpoint before full-draft assembly
- Rule:
  - write one question at a time: restatement, analysis, assumptions/symbols, model establishment and solution, results and analysis;
  - require human acceptance before inserting the question into the full paper template;
  - abstract, model establishment and solution, and results and analysis are high-priority review sections;
  - full first draft is assembled only after all question packets are accepted.
- Risk:
  - this adds review overhead, but reduces late-stage structural rewrites and unsupported result claims.
- Human approval:
  - user explicitly requested this writing logic.
- Git commit: pending

### Update ID: 2026-06-08-contest-template-prewrite-gate

- Date: 2026-06-08
- Source:
  - User requirement: when paper writing starts, draft according to the corresponding contest's prescribed template.
- Target layer:
  - live competition workflow
  - Chinese paper writing Skill rule
  - competition paper template gate
- Changed files:
  - `AGENTS.md`
  - `03_templates/competition_workflow/workflow_modes/live_competition_mode.md`
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `03_templates/competition_paper/contest_template_prewrite_gate.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - prewrite official-template selection gate
- Rule:
  - paper drafting must begin inside the active contest template or template logic;
  - if template authority is unclear, pause drafting and complete official source review;
  - final format compliance remains a separate Stage 12.8 submission gate.
- Risk:
  - active-year official template availability can change; the gate requires source capture rather than hard-coding previous-year formats.
- Human approval:
  - user requested direct workflow behavior change.
- Git commit: pending

### Update ID: 2026-06-08-chinese-paper-writer-question-paragraph-abstract

- Date: 2026-06-08
- Source paper or project:
  - User review of the CUMCM 2023 C C228 abstract-writing benchmark.
- Target Skill: `chinese-paper-writer`
- Changed files:
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/references/competition_abstract_writing.md`
  - `.agents/skills/chinese-paper-writer/templates/abstract_after_fullpaper.md`
  - `.agents/skills/chinese-paper-writer/checklists/abstract_competition_style_checklist.md`
  - `06_outputs/papers/abstract_writing_benchmark/CUMCM_2023_C_C228/generated_abstract.md`
  - `06_outputs/papers/abstract_writing_benchmark/CUMCM_2023_C_C228/abstract_writing_test_report.md`
- Update type:
  - CUMCM abstract paragraph-structure correction
  - question-level target-model-solution-result rule
- Reason: the previous model-chain-first abstract merged multiple competition questions and did not match the common excellent-paper structure where each question forms an independent paragraph.
- Verification:
  - C228 benchmark abstract now contains separate paragraphs for 问题一、问题二、问题三、问题四.
  - Skill reference, template, and checklist now reject replacing question-level paragraphs with one integrated model-chain paragraph.
- Risk: question-by-question paragraphs can become repetitive or overly long; cross-question links and evidence boundaries must still be retained.
- Human approval: user explicitly required changing the writing logic after identifying the structural error.
- Git commit: pending

### Update ID: 2026-06-08-chinese-paper-writer-excellent-abstract-rhythm

- Date: 2026-06-08
- Source paper or project:
  - User requested another upgrade to abstract-writing ability based on excellent-paper writing style.
  - Local official excellent-paper OCR samples reviewed: CUMCM 2022 A/B/C, 2023 A/B/C, 2024 A/B/C.
- Target Skill: `chinese-paper-writer`
- Changed files:
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/references/competition_abstract_writing.md`
  - `.agents/skills/chinese-paper-writer/references/excellent_abstract_style_patterns.md`
  - `.agents/skills/chinese-paper-writer/templates/abstract_after_fullpaper.md`
  - `.agents/skills/chinese-paper-writer/checklists/abstract_competition_style_checklist.md`
  - `06_outputs/papers/abstract_writing_benchmark/CUMCM_2023_C_C228/generated_abstract.md`
  - `06_outputs/papers/abstract_writing_benchmark/CUMCM_2023_C_C228/abstract_writing_test_report.md`
- Update type:
  - excellent-paper abstract rhythm extraction
  - question paragraph sentence-pattern upgrade
  - formal abstract vs audit-note separation
- Reason: the previous correction enforced separate paragraphs per question, but the paragraph-level rhythm still needed to match excellent-paper style: target, modeling basis, model construction, solution, and result.
- Verification:
  - C228 benchmark abstract keeps independent paragraphs for 问题一、问题二、问题三、问题四.
  - C228 question paragraphs now use excellent-paper-style progression such as 首先、随后、最后、结果表明.
  - Formal abstract no longer contains internal audit language such as `论文报告`, `待核验`, or `未复现`.
- Risk: copying rhythm is allowed, but copying excellent-paper wording, numerical claims, or unsupported model choices remains prohibited.
- Human approval: user requested improving abstract-writing ability according to excellent-paper writing style.
- Git commit: pending

### Update ID: 2026-06-08-chinese-paper-writer-abstract-workflow-integration

- Date: 2026-06-08
- Source paper or project:
  - User requested confirmation that the abstract-writing part is integrated with the current workflow.
- Target Skill: `chinese-paper-writer`
- Changed files:
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/templates/competition_paper_first_draft_outline.md`
  - `02_knowledge_base/04_views_by_task_type/writing_view.md`
  - `06_outputs/papers/abstract_writing_benchmark/workflow_integration_check.md`
- Update type:
  - workflow integration check
  - skill entrypoint routing
  - paper-template abstract stage routing
  - writing task-view indexing
- Reason: abstract writing rules were stable, but the current workflow needed an explicit route from the Skill entrypoint and paper draft template to the abstract reference, template, checklist, and stability evidence.
- Verification:
  - `SKILL.md` now lists `competition_abstract_writing.md`, `excellent_abstract_style_patterns.md`, `abstract_after_fullpaper.md`, and `abstract_competition_style_checklist.md`.
  - `competition_paper_first_draft_outline.md` now requires claim-evidence map, excellent abstract reference, abstract template, and checklist before final abstract insertion.
  - `writing_view.md` indexes the question-paragraph abstract rhythm capability and links to the stability test.
  - The older after-body abstract entry was revised to preserve one paragraph per question while expressing the whole model chain through short cross-question links.
  - `workflow_integration_check.md` records the final integration route and usage rule.
- Risk: future changes to abstract rules must keep SKILL.md, first-draft template, checklist, and writing view synchronized.
- Human approval: user asked to confirm integration success.
- Git commit: pending

### Update ID: 2026-06-08-official-paper-format-compliance-integration

- Date: 2026-06-08
- Source:
  - CUMCM official website and current-year official problem-package format files.
  - APMCM official website notices, problem packages, and officially hosted template resources.
  - COMAP official MCM/ICM instructions and summary-sheet resources.
- Target layer:
  - general presentation reference
  - competition paper checklist
  - contest profiles and live competition routing
- Changed files:
  - `02_knowledge_base/06_general_presentation/official_contest_paper_format_requirements.md`
  - `03_templates/competition_paper/official_format_compliance_checklist.md`
  - `03_templates/competition_workflow/contest_profiles/APMCM_profile_template.md`
  - `03_templates/competition_workflow/contest_profiles/CUMCM_profile_template.md`
  - `03_templates/competition_workflow/contest_profiles/MCM_ICM_profile_template.md`
  - `03_templates/competition_workflow/workflow_modes/live_competition_mode.md`
  - `AGENTS.md`
- Update type:
  - official-format compliance reference and final-submission gate
- Review decision:
  - retain the compliance workflow and checklist;
  - do not import unreviewed binary Word/LaTeX files;
  - require an active-year recheck before every submission;
  - treat reference-only templates as non-mandatory.
- Risk:
  - active-year rules can change; no previous-year rule or template may bypass the recheck gate.
- Human approval:
  - user requested direct repository integration followed by review and keep/remove decision.
- Git commit: pending
### Update ID: 2026-05-28-paper-flowchart-style-revision

- Date: 2026-05-28
- Source paper or project:
  - CUMCM 2024 C C038 official excellent paper, 图1总体思路框架
  - CUMCM 2024 B B159 official excellent paper, 图1问题三生产流程示意图
  - CUMCM 2023 B B477 official excellent paper, 图12计算流程图 and 图21航线计算流程图示
  - CUMCM 2023 A A0165 official excellent paper, 图5算法1的流程图
- Related case study:
  - `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md`
- Related knowledge cards:
  - none created in this update
- Target Skill:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/references/excellent_paper_flowchart_style.md`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/references/excellent_paper_flowchart_style.md`
  - `AGENTS.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - Skill main instruction revision
  - Skill reference addition
  - project flowchart policy refinement
- Reason: the first generated D2 flowchart was too template-like and did not follow the layout discipline of official excellent papers. The update separates full-paper route diagrams, process sketches, algorithm flowcharts, and comparison maps; requires a node evidence table before D2; discourages a forced single horizontal chain; and records multi-source official-paper layout references.
- Risk: the style rules are extracted from multiple official excellent papers but are still presentation heuristics, not proof that a specific modeling route is valid. Future flowcharts must still be grounded in the current paper's actual sections, formulas, algorithms, outputs, and validation evidence.
- Human approval: user explicitly requested revising the Skill's wording style and layout based on more than one excellent paper.
- Git commit: pending
### Update ID: 2026-05-25-second-pass-mock-judging-validation

- Date: 2026-05-25
- Source paper or project: CUMCM 2023 B, CUMCM 2024 B, and CUMCM 2024 C official-source case studies and second-pass mock judging
- Related case study:
  - `02_knowledge_base/01_case_studies/CUMCM_2023_B_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2024_B_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md`
- Related knowledge cards: indexed cards for CUMCM 2023 B, 2024 B, and 2024 C
- Target Skill: none
- Changed files:
  - `06_outputs/mock_judging_2023b_2024bc_second_pass.md`
  - `02_knowledge_base/03_pipeline_patterns/bathymetry_swath_partition_line_design_pipeline.md`
  - `02_knowledge_base/03_pipeline_patterns/sampling_estimation_expected_profit_decision_pipeline.md`
  - `02_knowledge_base/03_pipeline_patterns/multi_year_crop_planning_uncertainty_pipeline.md`
  - `02_knowledge_base/00_indices/pipeline_candidate_maturity_review.md`
  - `02_knowledge_base/00_indices/artifact_stability_audit.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - mock-judging report addition
  - pipeline maturity update from `candidate` to `validated_reference`
  - artifact stability audit update
- Reason: validate whether the first-pass mock-judging issue taxonomy remains useful across geometry coverage, sampling-to-decision, and crop-planning optimization cases. The second pass confirms that the taxonomy mostly holds, generalizes information constraints into constraint-contract risks, and adds heuristic-or-advanced-method overreach as a stable review category.
- Risk: these are validation references, not reproducible templates. Original code/result files remain unavailable or OCR-only; none of the three pipelines is ready for `reusable_template`, `stable_pipeline`, or `SKILL.md` updates.
- Human approval: user approved continuing with second-pass mock judging and stability audit before Skill upgrades.
- Git commit: pending
### Update ID: 2026-05-25-cumcm-2023-a-targeted-reaudit

- Date: 2026-05-25
- Source paper or project: CUMCM 2023 A official-source case study, A0165 official excellent paper, official guidance, and existing reproduction note
- Related case study: `02_knowledge_base/01_case_studies/CUMCM_2023_A_case_study.md`
- Related knowledge cards: indexed cards for CUMCM 2023 A optical-efficiency, coordinate interface, rated-output audit, and intelligent-algorithm misuse warnings
- Target Skill: none
- Changed files:
  - `02_knowledge_base/00_indices/CUMCM_2023_A_targeted_reaudit.md`
  - `02_knowledge_base/03_pipeline_patterns/optical_efficiency_structured_search_pipeline.md`
  - `02_knowledge_base/00_indices/artifact_stability_audit.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - targeted re-audit record
  - pipeline validation-status clarification
  - artifact stability audit update
- Reason: prior usability review marked CUMCM 2023 A as requiring targeted re-audit before problem-fit exemplar use. The re-audit confirms that A0165's broad mechanism-evaluator route is useful with caution, but Q2/Q3 rated-output compliance and official-template consistency remain unresolved and possibly inconsistent with the 60 MW requirement.
- Risk: future Skill upgrades may overgeneralize the attractive optical-efficiency pipeline while ignoring the hard rated-output gate. This update blocks use as a stable pipeline, scoring exemplar, product rubric, or Skill evidence until targeted reproduction exists.
- Human approval: user approved continuing artifact stability audit before Skill upgrades.
- Git commit: pending

### Update ID: 2026-05-28-urban-flood-stage6-13-paper-pressure-test

- Date: 2026-05-28
- Source paper or project: `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest`
- Related case study: none; synthetic workflow pressure test
- Related knowledge cards: none
- Target Skill: no direct Skill update in this step
- Changed files:
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/03_data/synthetic_cells.csv`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/03_data/synthetic_rainfall.csv`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/03_data/synthetic_resources.csv`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/05_code/run_all.py`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage6_expert_model_design.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage7_internal_handoff_audit.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage8_feasibility_test.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage9_final_route_selection.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage10_code_reproduction_and_results.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage11_figure_table_plan.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage11_5_visual_evidence_audit.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage12_paper_draft_plan.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage13_final_validity_audit.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/06_figures/`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/07_tables/`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/08_paper/urban_flood_pressure_test_draft.tex`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/08_paper/urban_flood_pressure_test_draft.pdf`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/09_audit/stage6_13_pressure_test_report.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/09_audit/excellent_paper_style_comparison.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/09_audit/latex_layout_review.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/09_audit/workflow_framework_review_and_innovation_advice.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/09_audit/paper_artifact_manifest.csv`
- Update type:
  - Stage 6-13 remaining workflow pressure test
  - synthetic data and runnable code addition
  - LaTeX paper draft and compiled PDF addition
  - visual QA and excellent-paper style comparison
  - workflow framework review and future optimization advice
- Reason: test whether the current workflow can continue from problem understanding and route design into expert modeling, reproducible code, result review, visualization evidence, Chinese LaTeX paper drafting, final audit, and framework-level reflection.
- Risk: this is a synthetic urban flood problem. It verifies workflow coherence, not real hydrologic validity, official contest performance, or transferable numerical parameters.
- Human approval: user requested continuing remaining pressure-test stages and generating a LaTeX paper draft for review.
- Git commit: pending

### Update ID: 2026-05-26-competition-stage-gate-and-problem-direction

- Date: 2026-05-26
- Source paper or project: user-approved competition workflow Skill optimization after training deposition review
- Related case study: cross-case workflow-level update; not promoted from a single paper
- Target Skill:
  - `problem-understanding-researcher`
  - `task-graph-classifier`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/problem-understanding-researcher/SKILL.md`
  - `.agents/skills/task-graph-classifier/SKILL.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - competition workflow stage-gate rule
  - Stage 1 question-by-question preliminary modeling direction output
  - Stage 2 verification/refinement of Stage 1 direction labels
- Reason: live competition use requires the first reading stage to identify each question's initial direction, such as evaluation, prediction, optimization, mechanism analysis, simulation, graph/network, classification, data processing, visualization, or writing. It also requires an explicit checkpoint rule so the workflow does not automatically advance before the current stage is satisfactory.
- Risk: preliminary directions are hypotheses, not final model selections. `task-graph-classifier` must still refine or split them based on dependencies, inputs, outputs, and deliverables.
- Human approval: user explicitly requested these workflow changes.
- Git commit: pending

### Update ID: 2026-05-26-modeling-expert-training-informed-optimization

- Date: 2026-05-26
- Source paper or project: cross-case training deposition from CUMCM 2022 A, 2022 C, 2023 B, 2024 C, WZU2026 project review, official guidance taxonomy, and user-approved Skill optimization
- Related case study: cross-case expert Skill update; no single case is promoted to a default model
- Target Skill:
  - `evaluation-modeling-expert`
  - `prediction-modeling-expert`
  - `optimization-modeling-expert`
  - `classification-modeling-expert`
  - `simulation-modeling-expert`
  - `mechanism-modeling-expert`
  - `graph-network-modeling-expert`
- Changed files:
  - `.agents/skills/evaluation-modeling-expert/SKILL.md`
  - `.agents/skills/evaluation-modeling-expert/references/training_informed_competition_use.md`
  - `.agents/skills/prediction-modeling-expert/SKILL.md`
  - `.agents/skills/prediction-modeling-expert/references/training_informed_competition_use.md`
  - `.agents/skills/optimization-modeling-expert/SKILL.md`
  - `.agents/skills/optimization-modeling-expert/references/training_informed_competition_use.md`
  - `.agents/skills/classification-modeling-expert/SKILL.md`
  - `.agents/skills/classification-modeling-expert/references/training_informed_competition_use.md`
  - `.agents/skills/simulation-modeling-expert/SKILL.md`
  - `.agents/skills/simulation-modeling-expert/references/training_informed_competition_use.md`
  - `.agents/skills/mechanism-modeling-expert/SKILL.md`
  - `.agents/skills/mechanism-modeling-expert/references/training_informed_competition_use.md`
  - `.agents/skills/graph-network-modeling-expert/SKILL.md`
  - `.agents/skills/graph-network-modeling-expert/references/training_informed_competition_use.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - expert Skill main-instruction optimization
  - expert reference support-layer addition
- Reason: expert Skills were previously too generic for live competition use. They now require model-choice rationale, alternative comparison, core formula or algorithm role, upstream input and downstream use, baseline/moderate/high-risk option awareness, validation, and misuse boundaries informed by training deposition.
- Risk: these changes improve expert behavior but do not make any specific paper method the default. Case-specific thresholds, parameters, algorithms, or constraints remain non-generalizable unless independently justified for the current problem.
- Human approval: user explicitly approved using training成果 to optimize original expert Skills.
- Git commit: pending

### Update ID: 2026-05-28-main-chain-practical-workflow-completion

- Date: 2026-05-28
- Source paper or project: user-approved practical competition workflow optimization based on prior training deposition, expert Skill updates, and main-chain review
- Related case study: cross-case workflow-level update; no single case is promoted to a default method
- Target Skill:
  - `modeling-idea-analyzer`
  - `pipeline-pattern-matcher`
  - `model-feasibility-tester`
  - `code-reproduction-orchestrator`
  - `model-validity-auditor`
  - `visualization-designer`
  - `chinese-paper-writer`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/modeling-idea-analyzer/SKILL.md`
  - `.agents/skills/modeling-idea-analyzer/templates/modeling_idea_report_template.md`
  - `.agents/skills/modeling-idea-analyzer/templates/route_comparison_table.md`
  - `.agents/skills/pipeline-pattern-matcher/SKILL.md`
  - `.agents/skills/pipeline-pattern-matcher/templates/whole_problem_route_comparison.md`
  - `.agents/skills/model-feasibility-tester/SKILL.md`
  - `.agents/skills/model-feasibility-tester/templates/feasibility_comparison_report.md`
  - `.agents/skills/code-reproduction-orchestrator/SKILL.md`
  - `.agents/skills/code-reproduction-orchestrator/templates/run_result_review_and_rollback.md`
  - `.agents/skills/model-validity-auditor/SKILL.md`
  - `.agents/skills/model-validity-auditor/checklists/result_reasonableness_and_rollback_checklist.md`
  - `.agents/skills/visualization-designer/SKILL.md`
  - `.agents/skills/visualization-designer/checklists/figure_table_evidence_audit_checklist.md`
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/templates/competition_paper_first_draft_outline.md`
  - `.agents/skills/chinese-paper-writer/checklists/excellent_paper_style_reference_checklist.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - main-chain Skill practical workflow completion
  - route/model selection template expansion
  - feasibility/code/result rollback support addition
  - visualization evidence audit addition
  - first-draft paper writing support addition
- Reason: the prior workflow was structurally correct but still too abstract for live competition use. This update requires question-level model options, core formula or algorithm roles, technical route diagrams, multi-model feasibility comparison, formal-result reasonableness review, rollback decisions, figure/table evidence audits, and same-type excellent-paper style references without copying.
- Risk: these files define workflow behavior and review gates; they do not make any specific algorithm, threshold, parameter, or excellent-paper structure mandatory. Current-problem analysis remains required.
- Human approval: user explicitly requested implementing the practical main-chain optimization plan.
- Git commit: pending

### Update ID: 2026-05-28-professional-domain-modeling-expert

- Date: 2026-05-28
- Source paper or project: user-identified workflow gap, prior domain training deposition, CUMCM 2022 A/2022 C/2023 B/2024 C lessons, WZU2026 project review
- Related case study: cross-case domain modeling discipline; no single domain method is promoted as default
- New Skill:
  - `professional-domain-modeling-expert`
- Target Skill:
  - `domain-knowledge-analyst`
  - `modeling-idea-analyzer`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/professional-domain-modeling-expert/SKILL.md`
  - `.agents/skills/professional-domain-modeling-expert/templates/domain_modeling_baseline_report.md`
  - `.agents/skills/professional-domain-modeling-expert/checklists/domain_fit_modeling_checklist.md`
  - `.agents/skills/professional-domain-modeling-expert/references/training_informed_domain_modeling.md`
  - `.agents/skills/domain-knowledge-analyst/SKILL.md`
  - `.agents/skills/modeling-idea-analyzer/SKILL.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - new Skill creation
  - competition workflow insertion at Stage 3.5
  - adjacent Skill handoff alignment
- Reason: the workflow lacked an early professional-domain modeling expert that can set the modeling tone before generic route selection. The new Skill translates collected literature, standards, industry facts, mechanisms, constraints, units, and data meaning into question-level professional modeling directions, formula sketches, and anti-formula-stacking guidance.
- Risk: this Skill must not invent professional facts, standards, thresholds, or formulas. Literature and excellent-paper methods remain references that need current-problem verification.
- Human approval: user approved the proposed design.
- Git commit: pending

### Update ID: 2026-05-28-urban-flood-stage1-5-pressure-test

- Date: 2026-05-28
- Source paper or project: synthetic workflow pressure test for `problem-understanding-researcher`, `task-graph-classifier`, `domain-knowledge-analyst`, `professional-domain-modeling-expert`, `modeling-idea-analyzer`, and `pipeline-pattern-matcher`
- Related case study: none; this is a synthetic workflow pressure test, not official-source training evidence
- Target Skill:
  - `problem-understanding-researcher`
  - `task-graph-classifier`
  - `domain-knowledge-analyst`
  - `professional-domain-modeling-expert`
  - `modeling-idea-analyzer`
  - `pipeline-pattern-matcher`
- Changed files:
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/01_problem/problem_statement.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage1_problem_understanding.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage2_task_graph.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage3_domain_analysis.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage3_5_domain_modeling_baseline.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage4_modeling_ideas.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/02_stage_outputs/stage5_technical_route.md`
  - `04_projects/Mock2026_UrbanFlood_Stage1_5_PressureTest/09_audit/stage1_5_pressure_test_review.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - workflow pressure test artifact addition
  - Stage 1-5 chain validation
- Reason: validate whether the new front-half competition workflow can handle a fresh synthetic urban waterlogging problem, especially whether `professional-domain-modeling-expert` improves the professional grounding before generic model selection.
- Result:
  - Stage 1: Accepted
  - Stage 2: Accepted
  - Stage 3: Accepted
  - Stage 3.5: Accepted
  - Stage 4: Branch
  - Stage 5: Accepted
- Risk: the project uses synthetic data and does not constitute official-source training evidence. Its conclusions should inform workflow usability, not domain knowledge promotion.
- Human approval: user requested implementing the next-stage workflow pressure test.
- Git commit: pending

### Update ID: 2026-05-26-modeling-idea-frontstage-skill-support-layer

- Date: 2026-05-26
- Source paper or project: cross-case training deposition readiness review, user human review feedback, and project-wide workflow alignment
- Related case study: cross-case support-layer update; no single case is promoted directly to a rule
- Related knowledge cards and indices:
  - `02_knowledge_base/02_knowledge_cards/model_interfaces/cross_case_interface_failure_patterns.md`
  - `02_knowledge_base/02_knowledge_cards/validation/cross_case_final_reproducibility_audit_closure.md`
  - `02_knowledge_base/02_knowledge_cards/writing/cross_case_abstract_claim_evidence_failure_patterns.md`
  - `02_knowledge_base/00_indices/skill_optimization_readiness_report_2026-05-26.md`
  - `02_knowledge_base/00_indices/training_deposition_execution_readiness_board.md`
- Target Skill:
  - `modeling-idea-analyzer`
  - `pipeline-pattern-matcher`
  - `chinese-paper-writer`
  - `model-interface-auditor`
  - `model-validity-auditor`
  - `code-reproduction-orchestrator`
  - `visualization-designer`
  - `external-skill-integrator`
- Changed files:
  - `AGENTS.md`
  - `.agents/skills/modeling-idea-analyzer/SKILL.md`
  - `.agents/skills/modeling-idea-analyzer/references/route_comparison_rules.md`
  - `.agents/skills/modeling-idea-analyzer/references/model_innovation_balance.md`
  - `.agents/skills/modeling-idea-analyzer/templates/modeling_idea_report_template.md`
  - `.agents/skills/modeling-idea-analyzer/templates/route_comparison_table.md`
  - `.agents/skills/pipeline-pattern-matcher/SKILL.md`
  - `.agents/skills/pipeline-pattern-matcher/references/question_chain_model_fit.md`
  - `.agents/skills/pipeline-pattern-matcher/templates/whole_problem_route_comparison.md`
  - `.agents/skills/pipeline-pattern-matcher/checklists/model_chain_fit_and_innovation_checklist.md`
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/references/model_choice_and_innovation_writing.md`
  - `.agents/skills/chinese-paper-writer/templates/model_choice_innovation_paragraph.md`
  - `.agents/skills/model-interface-auditor/SKILL.md`
  - `.agents/skills/model-interface-auditor/references/internal_interface_audit_boundary.md`
  - `.agents/skills/model-interface-auditor/checklists/internal_model_handoff_checklist.md`
  - `.agents/skills/model-validity-auditor/checklists/final_reproducibility_closure_checklist.md`
  - `.agents/skills/code-reproduction-orchestrator/references/run_contract_and_artifact_manifest.md`
  - `.agents/skills/visualization-designer/templates/figure_table_claim_evidence_map.md`
  - `.agents/skills/external-skill-integrator/references/external_skill_localization_examples.md`
- Update type:
  - Skill support-layer update after human review
  - minimal `SKILL.md` alignment after explicit human approval
  - project workflow alignment in `AGENTS.md`
- Reason: human review identified that the workflow should foreground mathematical modeling thought: why each model is chosen, what its horizontal advantage is, how it supports adjacent subproblems, and what innovation value it contributes. Interface and reproducibility checks remain required, but are reframed as backend quality-control gates rather than front-stage route-design language.
- Risk: these support files guide route comparison and writing style, but they do not yet prove that every future competition route will achieve a better innovation-stability balance. Future live-project use should record failures where moderate or high-risk innovation was attempted and then rejected.
- Human approval: user approved support-layer Skill changes and requested project-wide conflict and `AGENTS.md` alignment check.
- Git commit: pending
### Update ID: 2026-05-25-cumcm-2022-b-synthetic-bearing-validation

- Date: 2026-05-25
- Source paper or project: CUMCM 2022 B official-source case study, B030 official excellent paper, official guidance, and synthetic bearing-only feasibility run
- Related case study: `02_knowledge_base/01_case_studies/CUMCM_2022_B_case_study.md`
- Related knowledge cards:
  - `CUMCM_2022_B_bearing_angle_to_position_interface`
  - `CUMCM_2022_B_circular_formation_passive_localization`
  - `CUMCM_2022_B_formation_adjustment_task_chain`
  - `CUMCM_2022_B_bearing_only_geometry_ambiguity_warning`
  - `CUMCM_2022_B_adjustment_convergence_and_geometry_validation`
- Target Skill: none
- Changed files:
  - `05_scripts/reproduce_cumcm_2022_b_bearing_synthetic.py`
  - `06_outputs/tables/cumcm_2022_b_bearing_synthetic/`
  - `06_outputs/figures/cumcm_2022_b_bearing_synthetic/formation_overlay.svg`
  - `02_knowledge_base/03_pipeline_patterns/bearing_only_formation_localization_adjustment_pipeline.md`
  - `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_B_reproduction_note.md`
  - `02_knowledge_base/00_indices/pipeline_candidate_maturity_review.md`
  - `02_knowledge_base/00_indices/artifact_stability_audit.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - synthetic reproduction script addition
  - pipeline maturity update from `candidate` to `validated_reference`
  - reproduction note update
  - artifact stability audit update
- Reason: validate the reusable bearing-only interface with a runnable synthetic demo. The run generates receiver-local internal-angle observations, bearing-only localization results, unknown-transmitter residual ranking, signal-round contract, information-use audit, geometry residual audit, visual overlay, and artifact manifest.
- Risk: this is not a reproduction of B030's exact formulas, coordinates, or simulation results. The unknown-transmitter example records symmetry ambiguity, so identity resolution must remain an explicit audit item. The pipeline is not ready for `reusable_template`, `stable_pipeline`, or `SKILL.md` updates.
- Human approval: user approved continuing artifact stability audit before Skill upgrades.
- Git commit: pending
### Update ID: 2026-05-25-cumcm-2022-a-synthetic-wave-validation

- Date: 2026-05-25
- Source paper or project: CUMCM 2022 A official-source case study, A001 official excellent paper, official guidance, and synthetic heave-only ODE-to-power feasibility run
- Related case study: `02_knowledge_base/01_case_studies/CUMCM_2022_A_case_study.md`
- Related knowledge cards:
  - `CUMCM_2022_A_result_template_output_contract`
  - `CUMCM_2022_A_motion_solver_to_power_objective_interface`
  - `CUMCM_2022_A_mechanism_ode_rk4_solver`
  - `CUMCM_2022_A_heuristic_search_without_theory_warning`
  - `CUMCM_2022_A_dynamic_model_period_and_perturbation_validation`
- Target Skill: none
- Changed files:
  - `05_scripts/reproduce_cumcm_2022_a_wave_synthetic.py`
  - `06_outputs/tables/cumcm_2022_a_wave_synthetic/`
  - `06_outputs/figures/cumcm_2022_a_wave_synthetic/power_scan.svg`
  - `02_knowledge_base/03_pipeline_patterns/wave_energy_dynamic_response_power_optimization_pipeline.md`
  - `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_A_reproduction_note.md`
  - `02_knowledge_base/00_indices/pipeline_candidate_maturity_review.md`
  - `02_knowledge_base/00_indices/artifact_stability_audit.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - synthetic reproduction script addition
  - pipeline maturity update from `candidate` to `validated_reference`
  - reproduction note update
  - artifact stability audit update
- Reason: validate the reusable ODE-solver-to-average-power interface with a runnable synthetic heave-only demo. The run generates a synthetic parameter table, damping scan, RK4 versus `solve_ivp` solver comparison, step/window sensitivity table, selected time-series export, SVG power scan, artifact manifest, and boundary-aware reproduction report.
- Risk: this is not a reproduction of A001's exact formulas, appendix code, official result workbooks, or reported numerical optima. Synthetic parameters and a coarse grid-search optimum must not be promoted to a `reusable_template`, `stable_pipeline`, or `SKILL.md` rule.
- Human approval: user approved continuing artifact stability audit before Skill upgrades.
- Git commit: pending
### Update ID: 2026-05-25-cumcm-2024-c-single-year-lp-template-audit

- Date: 2026-05-25
- Source paper or project: CUMCM 2024 C official-source case study, C038 official excellent paper, official guidance, and single-year LP/template-audit skeleton run
- Related case study: `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md`
- Related knowledge cards:
  - `CUMCM_2024_C_crop_planning_progressive_chain`
  - `CUMCM_2024_C_workbook_to_optimization_contract`
  - `CUMCM_2024_C_land_crop_season_milp_constraints`
  - `CUMCM_2024_C_surplus_sales_linearization_interface`
  - `CUMCM_2024_C_feasibility_template_audit_gate`
- Target Skill: none
- Changed files:
  - `05_scripts/reproduce_cumcm_2024_c_lp_template_audit.py`
  - `06_outputs/tables/cumcm_2024_c_lp_template_audit/`
  - `02_knowledge_base/03_pipeline_patterns/multi_year_crop_planning_uncertainty_pipeline.md`
  - `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_C_reproduction_note.md`
  - `02_knowledge_base/00_indices/pipeline_candidate_maturity_review.md`
  - `02_knowledge_base/00_indices/artifact_stability_audit.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - LP/template-audit skeleton script addition
  - runnable validation evidence addition for an existing `validated_reference` pipeline
  - reproduction note update
  - artifact stability audit update
- Reason: validate the reusable workbook-to-optimization-to-template-audit interface with official 2024 C workbooks. The run parses official land/crop/statistics/templates, solves a single-year deterministic LP for waste and discount surplus cases, exports skeleton result workbooks for the 2024 sheet, and audits capacity, sales caps, surplus reconciliation, and template-cell mapping.
- Risk: this is not a reproduction of C038's DEGA route, full 2024-2030 plan, Q2 uncertainty model, Q3 correlation/substitution model, or reported profits. Twelve crop rows without 2023 planting records use an explicitly marked conservative fallback sales cap. The pipeline is not ready for `reusable_template`, `stable_pipeline`, or `SKILL.md` updates.
- Human approval: user approved continuing artifact stability audit before Skill upgrades.
- Git commit: pending
### Update ID: 2026-05-28-paper-flowchart-drawio-only

- Date: 2026-05-28
- Source paper or project: project-level flowchart workflow configuration
- Related case study: none
- Related knowledge cards: none
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `AGENTS.md`
  - `paper/figures/final-flow.drawio`
  - `paper/figures/final-flow-outline.md`
- Update type:
  - formal flowchart workflow replacement
  - draw.io / diagrams.net source-file standardization
  - D2 formal workflow removal
- Reason: align the project with the requested draw.io-only final paper flowchart workflow. The Skill now requires a paper-derived node-edge outline before generating `final-flow.drawio`, prohibits D2 and Mermaid as final formats, and avoids claiming SVG/PDF export unless an actual export tool is run.
- Risk: the created `final-flow.drawio` is only a placeholder draft and must be rewritten from the actual paper before use in a formal submission.
- Human approval: user requested replacing the formal D2 workflow with draw.io / diagrams.net.
- Git commit: pending
### Update ID: 2026-05-29-paper-flowchart-policy-simplification

- Date: 2026-05-29
- Source paper or project: project-level flowchart workflow configuration
- Related case study: none
- Related knowledge cards: none
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `AGENTS.md`
- Update type:
  - formal flowchart policy simplification
  - obsolete tool-specific prohibition wording removal
- Reason: keep the active workflow focused on draw.io / diagrams.net instead of repeatedly naming deprecated alternatives in policy and Skill text.
- Risk: none; the workflow remains source-first, outline-first, and export-honesty oriented.
- Human approval: user requested removing unnecessary deprecated-tool prohibition wording.
- Git commit: pending
### Update ID: 2026-05-29-paper-flowchart-drawio-cli-export

- Date: 2026-05-29
- Source paper or project: project-level flowchart workflow configuration
- Related case study: none
- Related knowledge cards: none
- Target Skill: `paper-flowchart`
- Changed files:
  - `package.json`
  - `scripts/export-flowchart.py`
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `AGENTS.md`
- Update type:
  - draw.io CLI export command addition
  - project script wrapper addition
- Reason: make diagrams.net / draw.io export callable from Codex with stable project commands for SVG and PDF generation.
- Risk: export depends on the local draw.io Desktop executable path or `DRAWIO_EXE`; the wrapper currently checks the requested local install path first.
- Human approval: user requested installing draw.io in `D:\Program Files\flow chart` and making it directly callable from Codex.
- Git commit: pending
### Update ID: 2026-05-29-paper-flowchart-template-grammar

- Date: 2026-05-29
- Source paper or project: project-level flowchart workflow configuration and existing CUMCM official-source case studies
- Related case study:
  - `02_knowledge_base/01_case_studies/CUMCM_2022_A_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2023_B_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2023_C_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2024_A_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2024_B_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md`
- Related knowledge cards: none
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/references/template_grammar.md`
  - `.agents/skills/paper-flowchart/templates/`
  - `.agents/skills/paper-flowchart/scripts/generate_template_drawios.py`
  - `AGENTS.md`
  - `paper/figures/final-flow.drawio`
  - `paper/figures/final-flow-outline.md`
- Update type:
  - template grammar addition
  - draw.io skeleton asset addition
  - mixed-type flowchart adaptation rule addition
- Reason: implement the approved B方案: excellent-paper patterns provide layout skeletons and combinable modules, while the actual paper node-edge route remains authoritative.
- Risk: the six skeletons are a seed library, not a complete empirical coverage proof. More official excellent papers should be added over time before treating any skeleton as stable for all live contests.
- Human approval: user selected B方案 and noted that mixed-type problems require template adaptation rather than fixed template filling.
- Git commit: pending
### Update ID: 2026-06-03-paper-flowchart-excellent-paper-rewrite

- Date: 2026-06-03
- Source paper or project: project-level Skill refinement using existing official-source CUMCM case studies and pipeline patterns
- Related case study:
  - `02_knowledge_base/01_case_studies/CUMCM_2022_A_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2022_B_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2022_C_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2023_A_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2023_B_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2023_C_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2024_A_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2024_B_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md`
- Related knowledge cards: none
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/references/excellent_paper_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/templates/final-flow-outline-template.md`
  - `.agents/skills/paper-flowchart/checklists/final_flowchart_audit.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - Skill rewrite
  - excellent-paper adaptation reference addition
  - outline template addition
  - final audit checklist addition
- Reason: user approved rewriting the flowchart Skill so future paper flowcharts can adapt national-contest excellent-paper route patterns while preserving current-paper evidence traceability.
- Risk: the seed cases cover 2022-2024 CUMCM A/B/C only; future official excellent-paper analysis should expand the skeleton evidence base before treating the library as complete.
- Human approval: user said "可以，可以参照国赛优秀论文的流程图来重写skills".
- Git commit: pending
### Update ID: 2026-06-03-paper-flowchart-refined-skeletons

- Date: 2026-06-03
- Source paper or project: project-level refinement after review of the rough six-template draw.io skeletons
- Related case study: same official-source CUMCM case-study seed set as `2026-06-03-paper-flowchart-excellent-paper-rewrite`
- Related knowledge cards: none
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/scripts/generate_template_drawios.py`
  - `.agents/skills/paper-flowchart/templates/01-mechanism-simulation-optimization.drawio`
  - `.agents/skills/paper-flowchart/templates/02-data-classification-recognition.drawio`
  - `.agents/skills/paper-flowchart/templates/03-prediction-decision-optimization.drawio`
  - `.agents/skills/paper-flowchart/templates/04-spatial-route-coverage.drawio`
  - `.agents/skills/paper-flowchart/templates/05-multistage-state-decision.drawio`
  - `.agents/skills/paper-flowchart/templates/06-planning-uncertainty-audit.drawio`
  - `.agents/skills/paper-flowchart/templates/template_index.md`
  - `.agents/skills/paper-flowchart/references/template_grammar.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - refined draw.io skeleton generation
  - template granularity rule addition
  - template index clarification
- Reason: user judged the six route skeletons too coarse; templates were upgraded from single-line seven-node chains to multi-node structures with a main chain, interface nodes, validation/audit band, and result convergence.
- Risk: templates are still layout starting points and must be rewritten from the current paper outline before use.
- Human approval: user said "这6个骨架有点太粗糙了" and then "尝试升级".
- Git commit: pending
### Update ID: 2026-06-03-paper-flowchart-question-block-rebuild

- Date: 2026-06-03
- Source paper or project: CUMCM 2024 C C038 flowchart sample and user review of failed model-type templates
- Related case study:
  - `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md`
- Related knowledge cards: none
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/references/question_block_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/excellent_paper_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/template_grammar.md` deleted
  - `.agents/skills/paper-flowchart/checklists/final_flowchart_audit.md`
  - `.agents/skills/paper-flowchart/templates/question-block-total-flow.drawio`
  - `.agents/skills/paper-flowchart/templates/final-flow-outline-template.md`
  - `.agents/skills/paper-flowchart/templates/template_index.md`
  - `.agents/skills/paper-flowchart/templates/01-mechanism-simulation-optimization.drawio` deleted
  - `.agents/skills/paper-flowchart/templates/02-data-classification-recognition.drawio` deleted
  - `.agents/skills/paper-flowchart/templates/03-prediction-decision-optimization.drawio` deleted
  - `.agents/skills/paper-flowchart/templates/04-spatial-route-coverage.drawio` deleted
  - `.agents/skills/paper-flowchart/templates/05-multistage-state-decision.drawio` deleted
  - `.agents/skills/paper-flowchart/templates/06-planning-uncertainty-audit.drawio` deleted
  - `.agents/skills/paper-flowchart/scripts/generate_template_drawios.py` deleted
  - `06_outputs/figures/cumcm_2024_c_flowchart_comparison/final-flow-outline.md`
  - `06_outputs/figures/cumcm_2024_c_flowchart_comparison/generated-flow.drawio`
  - `06_outputs/figures/cumcm_2024_c_flowchart_comparison/comparison_report.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - Skill method rebuild
  - obsolete model-type template removal
  - question-block flowchart template addition
  - CUMCM 2024 C sample regeneration
- Reason: user identified that the prior flowchart method was noncompliant with common CUMCM excellent-paper practice. The new method organizes the whole-paper flowchart by problem blocks and connects blocks through modeling relations.
- Risk: the new method is aligned with C038 and user experience, but should be tested on additional excellent papers before being treated as fully stable across all contest styles.
- Human approval: user explicitly requested implementation of the question-block rebuild plan.

### Update ID: 2026-06-03-apmcm-cn-optimization-reference-candidates

- Date: 2026-06-03
- Source paper or project: APMCM 2024 Chinese track official problem statements and official rules
- Related case study: none; official excellent paper full text and official post-contest guidance were not found in the official-source scan
- Related knowledge cards: none yet
- Target Skills:
  - `optimization-modeling-expert`
  - `chinese-paper-writer`
  - `visualization-designer`
  - `pipeline-pattern-matcher`
- Changed files:
  - `06_outputs/apmcm_reference_drafts/2024_cn_optimization_batch/`
  - `.agents/skills/optimization-modeling-expert/references/model_selection_rules.md`
  - `.agents/skills/optimization-modeling-expert/references/validation_and_metrics.md`
  - `.agents/skills/optimization-modeling-expert/references/misuse_warnings.md`
  - `.agents/skills/chinese-paper-writer/references/model_choice_and_innovation_writing.md`
  - `.agents/skills/chinese-paper-writer/references/competition_abstract_writing.md`
  - `.agents/skills/visualization-designer/references/optimization_strategy_result_tables.md`
  - `.agents/skills/pipeline-pattern-matcher/references/question_chain_model_fit.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - official-source reference draft addition
  - optimization model-selection reference addition
  - Chinese optimization writing pattern addition
  - optimization result-table reference addition
  - candidate pipeline reference addition
- Reason: user requested moving from review-ready APMCM Chinese optimization material drafts into the next stage. The reference additions preserve evidence boundaries while making reusable A/C problem lessons available to future Skills.
- Evidence boundary: based on official APMCM problem statements and rules only. No official excellent-paper full text or official post-contest guidance was found, so the additions remain reference-level candidates and do not update `SKILL.md`.
- Risk: single contest-year evidence can overfit to APMCM 2024 A/C if promoted too early. Future official excellent papers or guidance should trigger case studies and knowledge cards before stable pipeline promotion.
- Git commit: pending

### Update ID: 2026-06-03-apmcm-cn-optimization-card-pipeline-completion

- Date: 2026-06-03
- Source paper or project: APMCM 2024 Chinese track official problem statements A and C
- Related case study: none; full case-study confidence is reduced because official excellent paper full text and official post-contest guidance were not found
- Related knowledge cards:
  - `APMCM_2024_CN_A_geometry_to_parameter_optimization_chain`
  - `APMCM_2024_CN_A_small_binary_layout_enumeration`
  - `APMCM_2024_CN_A_shape_family_comparison_pitfall`
  - `APMCM_2024_CN_C_business_to_qubo_encoding`
  - `APMCM_2024_CN_C_qubo_decode_feasibility_validation`
  - `APMCM_2024_CN_C_cooperation_benefit_result_pattern`
- Target Skills:
  - `optimization-modeling-expert`
  - `chinese-paper-writer`
  - `visualization-designer`
  - `pipeline-pattern-matcher`
- Changed files:
  - `02_knowledge_base/02_knowledge_cards/problem_decomposition/APMCM_2024_CN_A_geometry_to_parameter_optimization_chain.md`
  - `02_knowledge_base/02_knowledge_cards/model_modules/APMCM_2024_CN_A_small_binary_layout_enumeration.md`
  - `02_knowledge_base/02_knowledge_cards/pitfalls/APMCM_2024_CN_A_shape_family_comparison_pitfall.md`
  - `02_knowledge_base/02_knowledge_cards/model_modules/APMCM_2024_CN_C_business_to_qubo_encoding.md`
  - `02_knowledge_base/02_knowledge_cards/validation/APMCM_2024_CN_C_qubo_decode_feasibility_validation.md`
  - `02_knowledge_base/02_knowledge_cards/writing/APMCM_2024_CN_C_cooperation_benefit_result_pattern.md`
  - `02_knowledge_base/03_pipeline_patterns/engineering_geometry_parameter_optimization_pipeline.md`
  - `02_knowledge_base/03_pipeline_patterns/business_optimization_to_qubo_pipeline.md`
  - `02_knowledge_base/00_indices/knowledge_card_index.csv`
  - `02_knowledge_base/00_indices/pipeline_index.csv`
  - `02_knowledge_base/04_views_by_task_type/optimization_view.md`
  - `06_outputs/apmcm_reference_drafts/2024_cn_optimization_batch/review_packet.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - knowledge card addition
  - candidate pipeline addition
  - task-type view update
  - review packet completion update
- Reason: user requested continuing the second stage after reference migration. The completion pass adds reusable knowledge-card and candidate-pipeline layers while preserving the evidence boundary.
- Evidence boundary: official problem statements only; no non-official solution notes, forums, CSDN, course materials, or unverified papers were used.
- Risk: candidate pipelines are useful for route matching but must not be treated as stable until official excellent papers, official guidance, or reproducible feasibility tests are added.
- Git commit: pending

### Update ID: 2026-06-03-apmcm-cn-c-qubo-attachments-deep-reading

- Date: 2026-06-03
- Source paper or project: APMCM 2024 Chinese track C official problem-package attachments 1-6
- Related case study: none; attachments are background/tutorial/reference materials, not official excellent papers
- Related knowledge cards:
  - `APMCM_2024_CN_C_qubo_penalty_reformulation_tutorial`
  - `APMCM_2024_CN_C_subqubo_scaling_strategy`
  - `APMCM_2024_CN_C_cross_domain_qubo_scenario_generalization`
- Target Skills:
  - `optimization-modeling-expert`
  - `chinese-paper-writer`
- Changed files:
  - `06_outputs/apmcm_reference_drafts/2024_cn_optimization_batch/APMCM_2024_CN_C_qubo_attachments_deep_reading.md`
  - `02_knowledge_base/02_knowledge_cards/model_modules/APMCM_2024_CN_C_qubo_penalty_reformulation_tutorial.md`
  - `02_knowledge_base/02_knowledge_cards/model_modules/APMCM_2024_CN_C_subqubo_scaling_strategy.md`
  - `02_knowledge_base/02_knowledge_cards/writing/APMCM_2024_CN_C_cross_domain_qubo_scenario_generalization.md`
  - `02_knowledge_base/00_indices/knowledge_card_index.csv`
  - `02_knowledge_base/04_views_by_task_type/optimization_view.md`
  - `.agents/skills/optimization-modeling-expert/references/model_selection_rules.md`
  - `.agents/skills/optimization-modeling-expert/references/validation_and_metrics.md`
  - `.agents/skills/chinese-paper-writer/references/model_choice_and_innovation_writing.md`
  - `06_outputs/apmcm_reference_drafts/2024_cn_optimization_batch/review_packet.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - official problem-package attachment deep reading
  - QUBO tutorial knowledge-card extraction
  - subQUBO scaling knowledge-card extraction
  - cross-domain QUBO scenario writing pattern extraction
- Reason: after completing the second-stage APMCM A/C knowledge cards and candidate pipelines, the next highest-value source was C problem's official attachment set, especially the QUBO tutorial and subQUBO reference.
- Evidence boundary: attachments are official problem-package references only. They support modeling-background references, not official excellent-paper conclusions.
- Risk: application-paper performance claims are domain- and hardware-specific; do not migrate acceleration ratios or experimental superiority claims into competition writing without reproduction.
- Git commit: pending

### Update ID: 2026-06-07-paper-flowchart-live-workflow-integration

- Date: 2026-06-07
- Source paper or project: user review of the current live competition workflow and existing `paper-flowchart` Skill
- Related case study: none
- Related knowledge cards: none
- Target Skill: `paper-flowchart`
- Changed files:
  - `AGENTS.md`
  - `03_templates/competition_workflow/README.md`
  - `03_templates/competition_workflow/workflow_modes/live_competition_mode.md`
  - `03_templates/competition_workflow/routing/skill_routing_matrix_template.md`
  - `03_templates/competition_workflow/contest_profiles/CUMCM_profile_template.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - live competition workflow integration
  - Stage 12.5 addition
  - routing matrix and CUMCM profile update
  - completion-criteria update
- Reason: the `paper-flowchart` Skill and project flowchart policy existed, but the stage-based live competition workflow did not automatically route to it. The integration adds an explicit near-final-paper flowchart stage before final validity audit.
- Boundary: Stage 5 technical route diagrams remain candidate-route artifacts. Stage 12.5 final paper flowcharts must be generated from the near-final paper and saved as editable draw.io sources with synchronization audit.
- Risk: final flowchart generation can consume competition time if started too early; the workflow therefore triggers it only after the main paper is mostly complete.
- Human approval: user identified that the latest flowchart had not been added to the workflow and requested correction.
- Git commit: pending

### Update ID: 2026-06-03-paper-flowchart-total-local-adjustment

- Date: 2026-06-03
- Source paper or project:
  - CUMCM 2023 B B477 flowchart benchmark
  - CUMCM 2023 C C228 flowchart benchmark
  - CUMCM 2024 B B159 flowchart benchmark
  - CUMCM 2024 C C038 prior regenerated sample
- Related case studies:
  - `02_knowledge_base/01_case_studies/CUMCM_2023_B_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2023_C_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2024_B_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2024_C_case_study.md`
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/references/question_block_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/total_local_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/checklists/final_flowchart_audit.md`
  - `.agents/skills/paper-flowchart/templates/final-flow-outline-template.md`
  - `.agents/skills/paper-flowchart/templates/template_index.md`
  - `.agents/skills/paper-flowchart/templates/local-geometry-formula-flow.drawio`
  - `.agents/skills/paper-flowchart/templates/local-model-interface-flow.drawio`
  - `.agents/skills/paper-flowchart/templates/local-algorithm-detail-flow.drawio`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/adjustment_report.md`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/CUMCM_2023_B_local-geometry-coverage.drawio`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/CUMCM_2023_C_local-interface-demand-pricing.drawio`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/CUMCM_2024_B_local-strategy-dp-uncertainty.drawio`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - total-plus-local flowchart workflow addition
  - local-detail diagram trigger rules
  - geometry/formula, model-interface, and algorithm-detail template addition
  - benchmark sample local-diagram supplementation
- Reason: multiple excellent-paper flowchart tests showed that question-block total charts can serve as drafts but remain too outline-like for geometry, algorithm, state-transition, uncertainty, and model-interface details. The adjustment keeps the question-block total chart and adds trigger-based local diagrams.
- Evidence count: four benchmark samples across spatial route planning, retail replenishment/pricing, production decision optimization, and crop-planning uncertainty optimization.
- Risk: local templates remain structural starts; final paper diagrams still need paper-specific formulas, variables, metrics, and layout refinement.
- Human approval: user requested "根据出现的问题做调整".
- Git commit: pending

### Update ID: 2026-06-03-paper-flowchart-panel-template-upgrade

- Date: 2026-06-03
- Source paper or project:
  - User review of the current paper-flowchart drafts and templates as still too rough
  - CUMCM 2024 B B159 panel-draft demonstration
- Related case studies:
  - `02_knowledge_base/01_case_studies/CUMCM_2024_B_case_study.md`
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/references/question_block_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/total_local_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/template_quality_rules.md`
  - `.agents/skills/paper-flowchart/checklists/final_flowchart_audit.md`
  - `.agents/skills/paper-flowchart/templates/template_index.md`
  - `.agents/skills/paper-flowchart/templates/final-flow-outline-template.md`
  - `.agents/skills/paper-flowchart/templates/question-block-panel-flow.drawio`
  - `.agents/skills/paper-flowchart/templates/local-geometry-formula-panel.drawio`
  - `.agents/skills/paper-flowchart/templates/local-model-interface-panel.drawio`
  - `.agents/skills/paper-flowchart/templates/local-algorithm-panel.drawio`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/CUMCM_2024_B_panel-draft.drawio`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/template_roughness_adjustment_report.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - preferred panel-style total-template addition
  - panel-style local-template addition
  - rough-template rejection gate addition
  - outline slot-detail requirement addition
- Reason: user judged the current drafts and templates too rough. The upgrade changes the default excellent-paper draft from a simple node chain to modeling panels with required slots for target, input, variables, model/formula, constraints, solver, output, and downstream interface.
- Evidence boundary: based on user review and prior multi-sample benchmark. The new panel templates are structural assets and still require paper-specific formulas and evidence before use.
- Human approval: user said "现在的底稿，模板都有点过于粗糙了".
- Git commit: pending

### Update ID: 2026-06-07-paper-flowchart-paper-synopsis-logic

- Date: 2026-06-07
- Source paper or project:
  - User correction that the flowchart should be a synopsis of the final paper body
  - CUMCM 2024 B B159 paper-synopsis demonstration
- Related case study:
  - `02_knowledge_base/01_case_studies/CUMCM_2024_B_case_study.md`
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/references/paper_synopsis_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/question_block_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/excellent_paper_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/template_quality_rules.md`
  - `.agents/skills/paper-flowchart/references/total_local_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/checklists/final_flowchart_audit.md`
  - `.agents/skills/paper-flowchart/templates/final-flow-outline-template.md`
  - `.agents/skills/paper-flowchart/templates/template_index.md`
  - `.agents/skills/paper-flowchart/templates/paper-synopsis-total-flow.drawio`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/CUMCM_2024_B_paper-synopsis-draft.drawio`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/CUMCM_2024_B_paper-synopsis-outline.md`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/paper_synopsis_logic_adjustment.md`
  - `02_knowledge_base/00_indices/skill_update_log.md`
- Update type:
  - final-paper synopsis logic rebuild
  - manuscript-flow synchronization map addition
  - paper-synopsis total template addition
  - final-paper terminology and evidence consistency gate addition
- Reason: user clarified that the flowchart should be a condensed visual representation of the final paper's writing, reasoning, evidence, and conclusion chain, rather than a separate reconstruction from initial modeling ideas or a mechanical extraction of the body.
- Risk: a true paper-synopsis flowchart requires a final or near-final paper. When only an early route or case-study summary exists, the result must be labeled as a route draft or evidence-based demonstration.
- Human approval: user explicitly requested to modify the flowchart logic.
- Git commit: pending
- Git commit: pending

### Update ID: 2026-06-07-paper-flowchart-topology-first-refactor

- Date: 2026-06-07
- Source paper or project:
  - User request to reconstruct after comparing current flowcharts against excellent-paper flowcharts
  - CUMCM 2024 C C038 original overall and question-level flowchart images
  - CUMCM 2024 B B159 OCR and current erroneous paper-synopsis sample
- Related evidence:
  - `00_raw_papers/CUMCM_2024_C/C038_official_paper_images/page_03.jpg`
  - `00_raw_papers/CUMCM_2024_C/C038_official_paper_images/page_05.jpg`
  - `00_raw_papers/CUMCM_2024_C/C038_official_paper_images/page_25.jpg`
  - `00_raw_papers/CUMCM_2024_C/C038_official_paper_images/page_33.jpg`
  - `00_raw_papers/CUMCM_2024_B/B159_official_paper_ocr.txt`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/excellent_paper_comparison_problem_report.md`
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/references/manuscript_logic_topology_rules.md`
  - `.agents/skills/paper-flowchart/references/paper_synopsis_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/question_block_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/template_quality_rules.md`
  - `.agents/skills/paper-flowchart/references/excellent_paper_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/references/total_local_flowchart_rules.md`
  - `.agents/skills/paper-flowchart/checklists/final_flowchart_audit.md`
  - `.agents/skills/paper-flowchart/templates/final-flow-outline-template.md`
  - `.agents/skills/paper-flowchart/templates/template_index.md`
  - `.agents/skills/paper-flowchart/scripts/audit_drawio_text.py`
  - `.agents/skills/paper-flowchart/templates/paper-synopsis-total-flow.drawio` deleted
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/CUMCM_2024_B_paper-synopsis-draft.drawio`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/CUMCM_2024_B_paper-synopsis-outline.md`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/CUMCM_2024_B_local-strategy-dp-uncertainty.drawio`
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/CUMCM_2024_B_panel-draft.drawio` deleted
  - `06_outputs/figures/excellent_paper_flowchart_benchmark/topology_first_refactor_report.md`
- Update type:
  - topology-first formal flowchart workflow
  - fixed formal total-template removal
  - B159 sample correction
  - deterministic draw.io text audit script addition
- Reason: excellent-paper comparison showed that the previous method still let templates dictate the figure, created false linear dependencies, used prose-heavy meta labels, and introduced unsupported B159 content. The new method requires an evidence-backed manuscript logic graph before layout selection.
- Evidence count: direct comparison from C038 original flowchart images, B159 OCR contradiction, and prior multi-sample benchmark failures.
- Risk: current C038 generated flowchart has only been downgraded in the report, not yet redrawn with the new topology-first method.
- Human approval: user requested "进行重构".
- Git commit: pending

### Update ID: 2026-06-07-paper-flowchart-layout-overlap-audit

- Date: 2026-06-07
- Source paper or project:
  - User review of the new C038 topology-first flowchart: visible line overlap problems remained.
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/SKILL.md`
  - `.agents/skills/paper-flowchart/checklists/final_flowchart_audit.md`
  - `.agents/skills/paper-flowchart/references/layout_overlap_audit_rules.md`
  - `.agents/skills/paper-flowchart/scripts/audit_drawio_layout.py`
  - `.agents/skills/paper-flowchart/templates/final-flow-outline-template.md`
  - `.agents/skills/paper-flowchart/templates/template_index.md`
  - `06_outputs/figures/cumcm_2024_c_flowchart_comparison/topology-first-generated-flow.drawio`
  - `06_outputs/figures/cumcm_2024_c_flowchart_comparison/topology-first-final-flow-outline.md`
  - `06_outputs/figures/cumcm_2024_c_flowchart_comparison/topology-first-comparison-report.md`
- Update type:
  - mechanical draw.io layout audit
  - edge crossing, edge overlap, and edge-through-node rejection gate
  - C038 sample waypoint repair
- Reason: correct model topology is not enough if the delivered draw.io has obvious line overlap; this is a preventable low-level quality failure and must be checked mechanically before delivery.
- Verification:
  - `python .agents/skills/paper-flowchart/scripts/audit_drawio_layout.py 06_outputs/figures/cumcm_2024_c_flowchart_comparison/topology-first-generated-flow.drawio` -> `nodes=29 edges=26 findings=0`
  - `python .agents/skills/paper-flowchart/scripts/audit_drawio_layout.py 06_outputs/figures/cumcm_2024_c_flowchart_comparison/topology-first-local-risk-correlation.drawio` -> `nodes=12 edges=10 findings=0`
- Risk: the script approximates draw.io routing when explicit waypoints are absent, so it is a hard gate for obvious geometry defects but does not replace rendered visual review.
- Human approval: user requested adding an audit skill/check to prevent line-overlap defects.
- Git commit: pending

### Update ID: 2026-06-08-paper-flowchart-route-quality-audit

- Date: 2026-06-08
- Source paper or project:
  - User review of C038 topology-first flowchart: lines still looked strange despite no overlap findings.
- Target Skill: `paper-flowchart`
- Changed files:
  - `.agents/skills/paper-flowchart/scripts/audit_drawio_layout.py`
  - `.agents/skills/paper-flowchart/references/layout_overlap_audit_rules.md`
  - `.agents/skills/paper-flowchart/checklists/final_flowchart_audit.md`
  - `06_outputs/figures/cumcm_2024_c_flowchart_comparison/topology-first-generated-flow.drawio`
  - `06_outputs/figures/cumcm_2024_c_flowchart_comparison/topology-first-final-flow-outline.md`
  - `06_outputs/figures/cumcm_2024_c_flowchart_comparison/topology-first-comparison-report.md`
- Update type:
  - route-quality extension to layout audit
  - non-orthogonal segment detection
  - excessive-detour detection
  - C038 sample route simplification
- Reason: a line can be technically non-overlapping but still visually noncompliant when it contains diagonal segments, excessive doglegs, or unnecessary long cross-module routing.
- Repair:
  - Removed the decorative long `global data -> Q3 Spearman analysis` edge.
  - Converted diagonal route segments to explicit orthogonal waypoints.
- Verification:
  - Before route-quality repair, C038 total graph reported 3 findings: 2 non-orthogonal segments and 1 excessive detour.
  - After repair: `python .agents/skills/paper-flowchart/scripts/audit_drawio_layout.py 06_outputs/figures/cumcm_2024_c_flowchart_comparison/topology-first-generated-flow.drawio` -> `nodes=29 edges=25 findings=0`.
  - Local graph remains `nodes=12 edges=10 findings=0`.
- Risk: route-quality thresholds are mechanical and conservative; rendered visual review remains required for label overlap and aesthetic polish.
- Human approval: user requested another inspection and modification based on strange/noncompliant lines.
- Git commit: pending
### Update ID: 2026-06-11-chinese-paper-writer-abstract-content-packet-audit

- Date: 2026-06-11
- Source:
  - User requested continued optimization of abstract-writing capability after reviewing the excellent-paper comparison draft.
  - CUMCM 2024 C C038 body-based rewritten abstract was used as the first capability test.
- Target Skill: `chinese-paper-writer`
- Changed files:
  - `.agents/skills/chinese-paper-writer/SKILL.md`
  - `.agents/skills/chinese-paper-writer/references/competition_abstract_writing.md`
  - `.agents/skills/chinese-paper-writer/references/excellent_abstract_style_patterns.md`
  - `.agents/skills/chinese-paper-writer/templates/abstract_after_fullpaper.md`
  - `.agents/skills/chinese-paper-writer/checklists/abstract_competition_style_checklist.md`
  - `.agents/skills/chinese-paper-writer/scripts/audit_competition_abstract.py`
- Update type:
  - question-level abstract content packet
  - model-type-specific abstract detail rules
  - mechanical abstract structure and writing-signal audit
- Rule:
  - Build each top-level question paragraph from target, basis, mathematical construction, solving action, principal result, interpretation, and downstream use.
  - Algorithm names must explain their solving action; numerical results must explain their meaning, comparison, condition, or decision implication.
  - Run the mechanical abstract audit before human review, while retaining evidence review and human judgment as the final gates.
- Reason: fixed paragraph structure alone cannot prevent short, unclear, or method-list abstracts. The capability needs a content extraction gate and a repeatable pre-review audit.
- Verification:
  - CUMCM 2024 C C038 body-based rewritten abstract passed the three-question structural and content-signal audit.
  - CUMCM 2022 A four-question test abstract passed structural checks while the audit exposed missing result signals and weak reasoning progression in the shorter question paragraphs.
  - CUMCM 2022 B two-question test abstract passed structural checks while the audit exposed weak reasoning progression in question two.
  - An intentionally incorrect expected question count was rejected, confirming the top-level-question hard gate.
  - `quick_validate.py` passed under UTF-8 mode: `Skill is valid!`
- Risk: keyword-based mechanical findings cannot establish mathematical correctness, result traceability, or true writing quality.
- Human approval: user explicitly requested optimization of abstract-writing capability.
- Git commit: pending

### Update ID: 2026-06-11-complete-writing-learning-loop

- Date: 2026-06-11
- Source:
  - User identified that the workflow could produce readable papers but had
    not learned excellent-paper language expression and structural handling.
  - User selected and approved the complete writing learning loop.
  - Existing official excellent-paper case studies, presentation notes, and
    nine-paper abstract benchmarks were used as the first evidence base.
- Target Skills:
  - `case-study-analyzer`
  - `knowledge-card-builder`
  - `chinese-paper-writer`
- Changed capability:
  - excellent-paper writing anatomy at paper, section, paragraph,
    sentence-group, and evidence-placement levels;
  - writing strategy cards with evidence-count and maturity boundaries;
  - writing-time strategy retrieval, section blueprint, paragraph-role
    drafting, reverse outline, and excellent-paper comparative review;
  - mechanical completeness, anti-copy, and stable-maturity audit;
  - cross-type writing strategy registry and first routing pressure test.
- Evidence boundary:
  - The first pressure test validates loop routing, artifact contracts, and
    differentiated structural strategy selection.
  - It does not establish that full-body prose quality has reached excellent
    paper level.
  - Body-writing strategies remain `candidate` or `cross_case_supported`
    until real-section paired rewrites and human comparative review are
    completed.
- Anti-imitation rule:
  - Preserve rhetorical jobs, move sequences, evidence placement, transition
    logic, and conclusion boundaries.
  - Rebuild all wording, formulas, variables, figures, tables, results, and
    claims from the current problem.
- Verification:
  - Complete section blueprint fixture passes the writing-learning artifact
    audit.
  - Incomplete fixture with copy-and-replace instructions is rejected.
  - Nine existing official excellent-paper cases produce differentiated
    section-writing routes rather than one universal template.
- Human approval: user explicitly confirmed the complete writing learning loop.
- Git commit: pending

### Update ID: 2026-06-12-filtered-enhanced-competition-language-gate

- Date: 2026-06-12
- Source:
  - User required further improvement from readable prose toward
    excellent-paper-level language quality.
  - User explicitly rejected `WZU2026_A_EV_Battery` as an excellent-paper
    language-learning source because the paper is immature.
  - Official page images from CUMCM 2022 A A001, 2022 C C155, and 2024 B B159
    were checked against OCR-derived observations.
- Target Skills:
  - `case-study-analyzer`
  - `knowledge-card-builder`
  - `chinese-paper-writer`
- Changed capability:
  - passage-level language source eligibility with positive, structure-only,
    negative, evidence-chain, and excluded roles;
  - explicit prohibition on counting project and practice papers as positive
    excellent-paper language evidence;
  - eight-dimension enhanced competition language rubric;
  - hard-fail rules, anonymized paired comparison packet, and release gate;
  - mechanical rejection of project-positive source records and incomplete
    blind-language review packets;
  - three official-source paired body-prose rewrite benchmarks.
- Evidence boundary:
  - The three enhanced drafts passed current-workflow rubric scoring and
    mechanical packet checks.
  - Independent human blind review and cross-reviewer stability are still
    pending, so body-language strategies are not promoted to
    `stable_reference`.
- WZU boundary:
  - `04_projects/WZU2026_A_EV_Battery` may be used only as a negative-language,
    evidence-chain, or before/after revision case.
  - It must not be used as a positive excellent-paper language source.
- Verification:
  - valid official positive source fixture passes;
  - invalid project-positive source fixture is rejected;
  - complete blind-language review fixture passes;
  - incomplete blind-language review fixture is rejected;
  - three official source eligibility records pass the mechanical audit;
  - three anonymization-ready comparison packets pass completeness audit while
    remaining unreleased pending human review.
- Human approval: user explicitly corrected the positive-language source
  boundary and requested continuation of the language-quality upgrade.
- Git commit: pending

### Update ID: 2026-08-28-nature-skills-secondary-capability-integration

- Date: 2026-08-28
- Source: latest `Yuan1z0825/nature-skills` snapshot already fixed at commit `bd4e415c1dcaf6df4ca701f8f8492a97e4b49921`.
- User authorization: requested that other verified Nature Skills also be considered for integration.
- Changed capability:
  - literature search/reading/citation verification now contribute source-role, locator, and claim-to-source discipline;
  - data/statistics/experiment-log concepts now contribute data provenance, analysis-unit, run record, uncertainty, and failure-preservation discipline;
  - reviewer/response concepts now contribute evidence pointers, severity, repair test, and only-verified-change tracking;
  - PPT/Image-to-PPT concepts now contribute optional evidence-led presentation and rendered-QA rules without changing paper figures.
- New support records:
  - `.agents/skills/problem-understanding-researcher/references/literature_research_citation_localization.md`
  - `.agents/skills/case-study-analyzer/references/source_grounded_paper_reading_localization.md`
  - `.agents/skills/code-reproduction-orchestrator/references/data_provenance_experiment_record_localization.md`
  - `.agents/skills/model-validity-auditor/references/statistics_and_pre_review_localization.md`
  - `.agents/skills/model-validity-auditor/templates/pre_review_issue_action_tracker.md`
  - `.agents/skills/visualization-designer/references/derived_presentation_localization.md`
  - `02_knowledge_base/00_indices/nature_skills_secondary_capability_integration_2026-08-28.md`
- Evidence boundary: these are support layers under existing project Skills. No external paper, statistic, citation, image, reviewer conclusion, or presentation claim becomes project evidence without verification and human acceptance.
- Verification: pending reference-link and whitespace audit.
- Git commit: pending

### Update ID: 2026-08-28-latest-nature-skills-localized-integration

- Date: 2026-08-28
- Source: latest verified `Yuan1z0825/nature-skills` GitHub snapshot at commit `bd4e415c1dcaf6df4ca701f8f8492a97e4b49921`; Apache-2.0 license retained.
- User authorization: explicitly requested pulling the latest Nature Skills and adapting them to the workflow.
- Target Skills:
  - `visualization-designer`
  - `chinese-paper-writer`
  - `external-skill-integrator`
  - `skill-evolution-manager`
- Changed capability:
  - pre-plot figure contract, multi-panel evidence-role design, rendered-PDF QA decision, and recheck after layout/data/text revision;
  - whole-paper naming/unit/metric/precision consistency sweep and rendered LaTeX-layout review;
  - explicit guardrails against separate teammate figures, unverified QA dependencies, AI graphics as evidence, and journal-specific rules being mistaken for contest rules.
  - whole-package on-demand reference routing for literature search and reading, citation verification, data/statistics and experiment records, writing/review, and presentation work; each route returns to the relevant project Skill for final judgment.
- Source snapshot and decision record:
  - `99_external/skill_sources/nature-skills-upstream-2026-08-28/`
  - `02_knowledge_base/00_indices/nature_skills_latest_integration_2026-08-28.md`
- Version hygiene: removed the superseded duplicate source snapshot `99_external/skill_sources/external_skills/` after verifying that the new snapshot contains the former five Nature modules plus the newer upstream modules. Active localized project Skills were retained.
- Evidence boundary:
  - only localized support-layer rules are active; `visualization-designer` and `chinese-paper-writer` retain final authority;
  - the full upstream package remains an external snapshot, and missing dependencies must be reported before installation or lower-quality substitution;
  - no Nature journal convention, visual example, or AI-generated schematic becomes competition evidence by itself.
- Verification: pending source-metadata, reference-link, and diff checks.
- Git commit: pending

### Update ID: 2026-08-25-question-baseline-adaptive-writing-delivery-gate

- Date: 2026-08-25
- Source:
  - User required the early technical route to remain concise and provisional,
    with detailed model and algorithm choices refined question by question.
  - User required each accepted question to become the current-best supported
    baseline before it feeds downstream questions.
  - User rejected Markdown-only question delivery and required formatted Word,
    editable LaTeX, compiled PDF, final figures/tables, core code, results, and
    a complete artifact list before the next question.
  - User clarified that teammate-transferred figures must be the final paper
    figures, not a separate WeChat or messaging design.
  - Current project artifacts and previously reviewed official CUMCM format,
    official post-contest/training resources, and eligible excellent-paper
    writing strategies supplied the audit basis.
- Target Skills:
  - `modeling-idea-analyzer`
  - `pipeline-pattern-matcher`
  - `model-feasibility-tester`
  - `model-interface-auditor`
  - `code-reproduction-orchestrator`
  - `chinese-paper-writer`
  - `visualization-designer`
- Changed capability:
  - concise route hypothesis separated from detailed question-level model
    commitment;
  - versioned question states from candidate through frozen baseline and
    explicit reopen/supersede handling;
  - problem-specific writing architecture derived from mathematical task,
    official guidance, eligible excellent-paper strategies, evidence type, and
    question-chain role;
  - detailed derivation and algorithm explanation depth contract;
  - DOCX/TeX/PDF semantic parity and human-accepted question delivery package;
  - one canonical final figure design with multiple format exports but no
    separate teammate or messaging layout;
  - mechanical structural audit for required question-delivery artifacts.
- New support files:
  - `.agents/skills/chinese-paper-writer/references/problem_specific_writing_architecture.md`
  - `.agents/skills/chinese-paper-writer/templates/problem_specific_question_writing_profile.md`
  - `.agents/skills/chinese-paper-writer/templates/question_final_delivery_manifest.md`
  - `.agents/skills/chinese-paper-writer/checklists/question_final_release_checklist.md`
  - `.agents/skills/visualization-designer/references/final_figure_export_standard.md`
  - `03_templates/competition_workflow/routing/question_baseline_state_contract.md`
  - `03_templates/competition_workflow/routing/question_delivery_manifest_template.json`
  - `05_scripts/audit_question_deliverables.py`
- Evidence boundary:
  - `current_best` means best supported among candidates actually tested under
    a common contract; it does not prove global optimality or automatic
    best-route selection.
  - Official event notices or video metadata do not establish detailed writing
    rules until the actual article, recording, slides, or transcript is read.
  - Excellent-paper structures remain candidate strategies and must be rebuilt
    from the current question's formulas, evidence, figures, tables, and
    conclusions.
- Verification:
  - question-delivery manifest JSON parses successfully;
  - `audit_question_deliverables.py --self-test` passes both complete-package
    and missing-PDF detection paths using the bundled runtime;
  - `git diff --check` reports no whitespace errors; line-ending warnings are
    repository/platform conversion notices only.
- Human approval: user explicitly requested the revised plan and instructed the
  workflow to be modified.
- Git commit: pending

### Update ID: 2026-08-26-data-abstract-cross-year-and-q2-delivery-pilot

- Date: 2026-08-26
- Source:
  - official 2025 overall evaluation and 2026 format notice;
  - official 2026 C-problem multi-year commentary covering 2020-2025;
  - verified CUMCM 2022 C, 2023 C, and 2024 C case studies and official guidance;
  - user correction that no single year or single excellent paper may become the only judging standard;
  - user requirement that missing necessary dependencies be reported before installation or any lower-quality substitute is used.
- Target Skills:
  - `chinese-paper-writer`
  - `knowledge-card-builder`
  - `skill-evolution-manager`
  - `visualization-designer`
  - `code-reproduction-orchestrator`
- Changed capability:
  - data-question abstract profile aligned to data conditions, validation contract, metric/uncertainty, decision use, and applicability boundary;
  - explicit cross-year, multi-paper, multi-source-role triangulation gate;
  - one canonical final figure set shared by Word, LaTeX, PDF, and teammate transfer;
  - versioned Q2 paper/code/figure/table/audit delivery package;
  - native editable Word equations, two-pass XeLaTeX compilation, and visual/semantic parity review;
  - missing-dependency user-consent gate with prohibition on quality-lowering fallback.
- New support files:
  - `.agents/skills/chinese-paper-writer/references/data_problem_abstract_scoring_alignment.md`
  - `02_knowledge_base/02_knowledge_cards/writing/data_problem_abstract_score_aligned_cross_year.md`
  - `02_knowledge_base/07_official_guidance/CUMCM_2026_data_problem_abstract_scoring_guidance_note.md`
  - `04_projects/APMCM2026_B_Chip_Thermal_Optimization/11_question_deliverables/Q2/v1/`
- Evidence boundary:
  - official evaluation dimensions are broad judging principles, not a fabricated numerical scoring formula;
  - excellent papers provide candidate structures and expression strategies, not official rules;
  - the 2025 C132 paper was source-verified and visually inspected but was not promoted as a standalone standard or full case study;
  - Q2 remains `paper_ready` and is not `human_accepted` or `frozen_baseline`.
- Verification:
  - data-profile abstract mechanical audit passes after isolating the formal abstract section;
  - Q2 prediction-realism audit reproduced in the existing math-modeling environment;
  - Q2 LaTeX compiled twice to a 10-page PDF with resolved references;
  - Q2 Word rendered through Microsoft Word 2024 and all pages were visually inspected;
  - duplicate cross-reference prefixes, plain-text inline formulas, and split result table were repaired.
- Human approval: pending review of the Q2 package and abstract draft.
- Git commit: pending

### Update ID: 2026-08-28-cumcm-2025-c-multisource-data-writing-closure

- Date: 2026-08-28
- Source:
  - official national CUMCM 2025 problem archive and Problem C workbook;
  - 2025 C official post-contest lecture, 54 original slide images with key pages 49--52 cross-checked against OCR;
  - C023 and C132 official display papers, separately stored, OCRed, analyzed as full cases, and screened at passage level;
  - existing CUMCM 2022--2024 data-problem cases and the 2025/2026 official evaluation-format evidence already in the repository;
  - user requirement to preserve the team's progressive abstract rhythm, avoid conclusion-first question openings, use mathematical-modeling rather than engineering-process prose, and never treat one paper/year as the sole standard.
- Target Skills:
  - `case-study-analyzer`
  - `knowledge-card-builder`
  - `chinese-paper-writer`
  - `model-validity-auditor`
  - `skill-evolution-manager`
- Changed capability:
  - direct 2025 C gates for repeated observations, ordered BMI grouping, risk-based timing and decision-rule completion;
  - two independent 2025 C case studies and a paper-guidance comparison rather than a single-paper benchmark;
  - passage-level split: C023 Q2 abstract move accepted as a limited positive rhetorical benchmark; C132 retained as structure-only evidence;
  - opt-in `team-progressive` abstract profile with task/basis-first openings and real-step connector progression;
  - data-question body sequence `observation unit -> statistical/decision object -> formulation -> algorithm -> grouped/common-contract validation -> result boundary`;
  - formal-body audit for workflow/backend/delivery/version/interface jargon.
  - evidence-based Word formula backend policy: editable OMML plus canonical LaTeX remains the automated default; manual MathType is allowed, while unified MathType automation remains rejected until a reproducible representative-document gate passes.
- New support files:
  - `02_knowledge_base/01_case_studies/CUMCM_2025_C_C023_case_study.md`
  - `02_knowledge_base/01_case_studies/CUMCM_2025_C_C132_case_study.md`
  - `02_knowledge_base/07_official_guidance/CUMCM_2025_C_official_guidance_note.md`
  - `02_knowledge_base/06_general_presentation/CUMCM_2025_C_C023_C132_guidance_writing_comparison.md`
  - two passage-level language-source records and four reusable knowledge cards;
  - `.agents/skills/chinese-paper-writer/references/team_progressive_data_writing_profile.md`
  - `.agents/skills/chinese-paper-writer/scripts/audit_competition_paper_language.py`
  - `.agents/skills/chinese-paper-writer/references/word_formula_backend_policy.md`
- Evidence boundary:
  - Official guidance supplies problem-specific validity and failure signals, not a numerical abstract scoring table.
  - C023 and C132 supply candidate route and writing evidence; neither paper is uniformly positive or a judging standard.
  - OCR is navigation support. Formulae, exact values and code are not treated as reproduced results.
  - Team connector and paragraph-opening preferences are an explicit style profile, not an official rule.
  - Independent human blind review remains required before upgrading正文 strategies to `stable_reference`.
- Verification:
  - OCR completed for 54 official lecture slides, 122 C023 pages and 65 C132 pages using the existing `paddleocr-local` environment; no dependency installation or lower-quality fallback was used;
  - source-eligibility audits pass for C023 and C132 records;
  - team-progressive/data-profile abstract fixture passes;
  - conclusion-first fixture is detected;
  - internal-process-language fixture fails under strict mode as intended;
  - the existing APMCM 2026 B five-question abstract passes the team-progressive profile, with Q2 under the data profile;
  - the existing Q2 paper-ready TeX passes the strict formal-language audit.
  - prior MathType trials were re-audited: one whole-document trial produced zero OLE equations and residual TeX text, while other batch conversion attempts blocked or raised Visual Basic dialogs; verified OMML packages retain editable objects and semantic-source parity.
- Human approval: user explicitly requested completion of unfinished learning and workflow optimization, then on 2026-08-28 explicitly confirmed that the body-writing strategy passes. The data-question body architecture is therefore active as a `human_accepted_team_baseline`; independent acceptance of each future question packet remains question-specific, and universal `stable_reference` status is not claimed.
- Git commit: pending
