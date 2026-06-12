# Training Deposition Completion Tracking

- Created: 2026-05-26
- Scope: current repository training artifacts after the first stability audit.
- Purpose: convert the training-deposition completion plan into repository-trackable evidence tasks.
- Boundary: this file does not approve `SKILL.md` edits, new Skills, or default modeling rules.

## 1. Completion Policy

The current stage is training-deposition completion.

Allowed actions:

1. add case-study re-audit notes;
2. add knowledge cards;
3. add cross-case indices;
4. add domain and presentation references;
5. add reproduction contracts and artifact manifests;
6. add task-type view entries.

Forbidden actions at this stage:

1. changing any `SKILL.md`;
2. creating a new Skill;
3. promoting one excellent-paper method to a default rule;
4. treating OCR appendix code as runnable source;
5. treating unreproduced excellent-paper numbers as benchmarks.

## 2. Priority Queue

| Direction | Current level | Target level | Required completion evidence | First concrete output | Status |
|---|---|---|---|---|---|
| CUMCM 2022 C compositional-data classification reproduction | `validated_reference` | `reusable_template_ready` | official attachment baseline, row-sum audit, CLR or comparable preprocessing, unknown-sample interface, sensitivity report, artifact manifest | reusable reproduction closure note and checklist candidate | in progress |
| CUMCM 2024 C multi-year crop-planning template export | `validated_reference` | `reusable_template_ready` | 2024-2030 rotation, bean-rotation audit, Q2 uncertainty, Q3 correlation/substitution, complete result workbook export | multi-year reproduction contract | pending |
| CUMCM 2023 B bathymetry route audit | `validated_reference` | `reusable_template_ready` | route coordinates, overlap/leakage audit, raw/interpolated terrain comparison, template export | route-audit evidence contract | pending |
| CUMCM 2024 B sampling-to-decision uncertainty chain | `validated_reference` | `reusable_template_ready` | sampled parameter state, confidence/bound/distribution label, quality-state transition, expected-profit rerun, uncertainty decision table | interface failure and uncertainty rerun card | pending |
| WZU2026 project workflow reverse distillation | project case | `workflow_template_candidate` | run command contract, artifact manifest, figure/table evidence map, final audit closure, failure-and-fix list | workflow evidence map and domain/presentation seeds | in progress |

## 3. Cross-Artifact Evidence Matrix

| Evidence gate | Existing evidence | Missing evidence | Completion target |
|---|---|---|---|
| Source traceability | official source packets for 2022-2024 A/B/C; WZU project source notes | 2021 and 2025 problem-statement completion; source confidence table for every new unit | each new unit has source URL, source type, access date, and confidence |
| Problem fit | case studies include problem-fit discussion | targeted re-audit still needed for CUMCM 2023 A; batch comparison not uniform | official requirement vs paper response table exists for each promoted case |
| Model/data/result interface | many interface cards exist | cross-case failure taxonomy is incomplete | interface failure pattern card and view entries exist |
| Reproducibility | four minimal reproduction scripts; WZU project run reports | no unified run contract; several pipelines lack runnable route audit | each reproduction sample has command, inputs, outputs, seed/parameter, artifact manifest |
| Figure/table conclusion traceability | WZU evidence-stack card; several presentation notes | root general-presentation directory was empty | figure/table evidence map seed exists and is extended by future cases |
| Blind-imitation boundary | skill evolution files include do-not-update lists | boundaries are scattered across source packets | central do-not-generalize list remains linked from maturity reviews |

## 4. Promotion Gates

| From | To | Required evidence | Not enough |
|---|---|---|---|
| `candidate_keep` | `validated_reference` | official source, case study, model interface, mock judging or minimal reproducibility evidence | award level or attractive method |
| `validated_reference` | `reusable_template_ready` | repeated input-output structure, runnable command or auditable artifact, failure cases, reusable checklist/template skeleton | one successful reproduction only |
| `reusable_template_ready` | `stable_pipeline` | at least two independent cases or one official case plus one full project, clear unsuitable conditions, known failure modes | single contest problem |
| `stable_pipeline` | Skill support-layer proposal | `skill-evolution-manager` recommendation with exact target files and human approval | automatic migration |
| Skill support-layer proposal | `SKILL.md` candidate | stable repeated pattern changes core reasoning order or scope | convenience or style preference |

## 5. Immediate File-Level Work Items

| Work item | Output file | Completion meaning |
|---|---|---|
| official guidance taxonomy | `02_knowledge_base/00_indices/official_guidance_cross_case_taxonomy.md` | official guidance lessons become searchable without becoming rules |
| reproduction contract inventory | `02_knowledge_base/00_indices/reproduction_run_all_contract_inventory.md` | runnable evidence and missing run contracts are explicit |
| interface failure card | `02_knowledge_base/02_knowledge_cards/model_interfaces/cross_case_interface_failure_patterns.md` | interface risks are captured as knowledge-card evidence |
| final reproducibility audit card | `02_knowledge_base/02_knowledge_cards/validation/cross_case_final_reproducibility_audit_closure.md` | final audit requirements are captured before Skill checklist proposal |
| abstract failure card | `02_knowledge_base/02_knowledge_cards/writing/cross_case_abstract_claim_evidence_failure_patterns.md` | writing lessons stay at card level |
| figure/table evidence seed | `02_knowledge_base/06_general_presentation/figure_table_claim_evidence_map_seed.md` | presentation evidence map exists outside Skill files |
| domain reference seeds | `02_knowledge_base/05_domain_knowledge/*.md` | domain constraints no longer live only inside project/case notes |

## 5.1 Sample-Level Completion Contracts

| Direction | Contract file | Contract status | Next implementation action |
|---|---|---|---|
| CUMCM 2022 C compositional-data classification | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_C_reproduction_completion_contract.md` | evidence requirements defined | implement or audit workbook-to-classification closure and artifact manifest |
| CUMCM 2023 B bathymetry route audit | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2023_B_route_audit_completion_contract.md` | evidence requirements defined | build route-coordinate and overlap/leakage audit reproduction |
| CUMCM 2024 B sampling-decision uncertainty | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_B_uncertainty_decision_completion_contract.md` | evidence requirements defined | build parameter-status and expected-profit uncertainty rerun |
| CUMCM 2024 C multi-year template export | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_C_multiyear_template_completion_contract.md` | evidence requirements defined | extend one-year skeleton to multi-year/template workflow |
| WZU2026 project workflow reverse distillation | `04_projects/WZU2026_A_EV_Battery/09_audit/project_workflow_evidence_map_2026-05-26.md` | evidence map seeded | add consolidated run manifest and claim-evidence table |
| external Skill localization boundary | `02_knowledge_base/00_indices/external_skill_localization_evidence_boundary.md` | boundary defined | add adoption/rejection examples before any support-layer proposal |

## 5.2 Evidence Closure Files

| Direction | Closure file | Closure decision |
|---|---|---|
| CUMCM 2022 C compositional-data classification | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2022_C_reproduction_closure_report_2026-05-26.md` | baseline workflow has runnable artifacts and manifest; still needs sensitivity/failure example before template proposal |
| CUMCM 2024 C single-year template skeleton | `02_knowledge_base/07_official_guidance/source_packets/CUMCM_2024_C_single_year_template_closure_report_2026-05-26.md` | workbook-to-LP-to-template interface is closed for 2024 skeleton; full multi-year workflow remains pending |
| WZU2026 project run manifest | `04_projects/WZU2026_A_EV_Battery/09_audit/project_run_manifest_2026-05-26.md` | project evidence is organized as a workflow-template seed; exact command list still pending |
| WZU2026 figure/table claim map | `04_projects/WZU2026_A_EV_Battery/09_audit/figure_table_claim_evidence_map_2026-05-26.md` | project figure/table evidence map exists; producing-script and paper-location columns still need verification |

## 6. Current Decision

No current artifact is approved for direct `SKILL.md` optimization.

The next correct move is to request human approval for the support-layer optimization batch defined in:

```text
02_knowledge_base/00_indices/skill_optimization_readiness_report_2026-05-26.md
```

This means selected references, templates, and checklists are now ready for direct optimization, but `SKILL.md` and new-Skill changes remain blocked.
