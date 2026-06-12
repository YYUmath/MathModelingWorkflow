# Competition Workflow Template Design

- Date: 2026-05-24
- Scope: document-driven workflow templates for contest profiles, workflow modes, Skill routing, and prior training usability review.
- Status: approved for first template implementation.

## 1. Goal

The repository already has strong project Skills, but they are currently routed through one broad mathematical modeling workflow. The first upgrade should not rewrite Skills. It should add a document-driven routing layer that separates:

1. contest type, such as CUMCM or MCM/ICM;
2. workflow mode, such as official-source training, mock judging, live competition, or postmortem evolution;
3. Skill sequence and required outputs;
4. evidence gates for prior training results.

## 2. Non-goals

This design does not:

1. modify `AGENTS.md`;
2. modify any `.agents/skills/*/SKILL.md`;
3. promote old training results into stable Skill rules;
4. build command-line automation or a web app;
5. claim previous OCR-based paper analysis is fully reproducible.

## 3. File Layout

Create templates under:

```text
03_templates/competition_workflow/
  README.md
  contest_profiles/
    CUMCM_profile_template.md
    MCM_ICM_profile_template.md
  workflow_modes/
    official_source_training_mode.md
    mock_judging_mode.md
    live_competition_mode.md
    postmortem_skill_evolution_mode.md
  routing/
    project_start_packet_template.md
    skill_routing_matrix_template.md
    prior_training_usability_gate.md
```

Create one current-state review under:

```text
02_knowledge_base/00_indices/cumcm_prior_training_usability_review.md
```

## 4. Routing Model

Every future task should first choose:

```text
contest_profile + workflow_mode -> skill_route + output_contract + evidence_gate
```

Example:

```text
CUMCM + official_source_training
-> case-study-analyzer
-> knowledge-card-builder
-> modeling-idea-analyzer when route extraction is useful
-> pipeline-pattern-matcher when a full-problem chain is reusable
-> code-reproduction-orchestrator when code/result artifacts exist
-> skill-evolution-manager
```

The same Skills remain reusable, but the routing changes by contest and mode.

## 5. Prior Training Usability Gate

Previous training results should be classified before use:

1. `usable_reference`: may support case understanding, knowledge cards, or examples.
2. `usable_with_caution`: may be used, but must carry confidence limits.
3. `needs_supplement`: keep existing output, add missing verification or guidance comparison.
4. `needs_targeted_retraining`: redo the affected sections, not the whole case.
5. `do_not_generalize`: do not use as a Skill rule, stable pipeline, numerical benchmark, or reproducible code pattern.

The gate checks source completeness, official problem fit, OCR reliability, artifact availability, result-file verification, code reproducibility, official guidance comparison, card indexing, and pipeline maturity.

## 6. Conflict Avoidance

To avoid architecture conflicts:

1. old case studies remain in `02_knowledge_base/01_case_studies/`;
2. old cards remain in `02_knowledge_base/02_knowledge_cards/`;
3. old pipeline patterns remain candidate unless repeated evidence justifies promotion;
4. the new templates only guide future routing;
5. any future Skill update still requires `skill-evolution-manager` and explicit human approval.

## 7. First-stage Success Criteria

The template layer is useful if it can answer these questions before work starts:

1. Which contest profile is active?
2. Which workflow mode is active?
3. Which Skills should be used, and in what order?
4. What outputs are required?
5. Which prior training results are allowed as evidence?
6. Which prior results need supplement or targeted retraining?
