# Candidate Maturity Gate

Use this gate before upgrading a candidate pipeline, knowledge pattern, reusable code pattern, checklist item, or Skill support idea.

This gate does not upgrade `SKILL.md` automatically. It only decides whether a candidate should remain a case reference, become a validated reference, become a reusable template, become a stable pipeline, or be proposed as a Skill rule.

## 1. Maturity Labels

| Label | Meaning | Allowed use | Forbidden use |
|---|---|---|---|
| `candidate` | One official-source case or one project shows reusable value. | Case study reference, candidate route, training example. | Stable Skill rule, automatic scoring rule, benchmark. |
| `validated_reference` | Evidence is supported by at least two consistent sources, or one source plus one successful mock-judging pass. | Route recommendation with caveats, checklist support, teaching reference. | Default route without problem-specific analysis. |
| `reusable_template` | Inputs, outputs, required checks, and reproduction steps are explicit. | Template, checklist, reproducible project starter. | Claiming numerical validity without running code. |
| `stable_pipeline` | Repeated cases or projects show the pipeline works across variants, with known risks. | Standard candidate route in route comparison. | Mandatory use for all similar-looking problems. |
| `skill_rule_candidate` | The insight may affect core Skill reasoning order or required output. | Human-reviewed proposal for `SKILL.md` or Skill checklist update. | Direct `SKILL.md` edit without approval. |

## 2. Evidence Requirements

| Gate dimension | Required evidence | Failure impact |
|---|---|---|
| Source traceability | Official problem, paper, guidance, attachment, or project path is recorded. | Remain `candidate` or demote to case-only note. |
| Problem fit | The pattern answers the original problem requirements, not only the author's restatement. | Do not use as route exemplar. |
| Interface clarity | Inputs, outputs, and downstream use are explicit across stages. | Do not promote beyond `candidate`. |
| Reproducibility | Runnable command, data path, output manifest, or minimum reproduction plan exists. | Do not promote to `reusable_template`. |
| Validation evidence | Sensitivity, robustness, residual, consistency, or baseline checks are recorded. | Do not promote to `stable_pipeline`. |
| Blind-imitation boundary | Non-transferable parts and misuse risks are explicit. | Do not use in Skill rules. |
| Repeated evidence | Multiple cases, projects, or mock-judging passes support the same pattern. | Keep maturity conservative. |
| Human approval | Skill or support-layer edits are approved and logged. | Do not modify Skills. |

## 3. Upgrade Decisions

| Current label | Upgrade target | Minimum condition |
|---|---|---|
| `candidate` | `validated_reference` | One additional official case, actual project reuse, or successful mock-judging pass confirms the issue categories and interfaces. |
| `validated_reference` | `reusable_template` | Input-output contract, checklist, and at least one runnable or manually reproducible workflow exist. |
| `reusable_template` | `stable_pipeline` | Repeated use across variants shows stable problem fit, known failure modes, and reproducible outputs. |
| `stable_pipeline` | `skill_rule_candidate` | The pattern changes default reasoning order, required audit checks, or route-selection rules across many tasks. |

## 4. Required Review Table

| Candidate | Current label | Evidence count | Reproduction status | Mock-judging result | Proposed action | Files to update |
|---|---|---:|---|---|---|---|
|  |  |  |  |  |  |  |

## 5. Exit Actions

Use one of these actions:

| Action | Meaning |
|---|---|
| `keep_candidate` | Valuable but still single-case or weakly reproduced. |
| `validate_reference` | Safe to cite as a reviewed reference with caveats. |
| `build_template` | Create or update a template/checklist/script before any further maturity upgrade. |
| `merge_candidates` | Combine several overlapping candidates into a broader pattern. |
| `targeted_reproduce` | Run a minimal reproduction before deciding. |
| `demote_case_only` | Keep only as case-specific experience. |
| `propose_skill_update` | Draft a Skill evolution proposal for human approval. |

## 6. Skill Evolution Boundary

Before any Skill support file, checklist, script, or `SKILL.md` change:

1. run `skill-evolution-manager`;
2. list exact files to change;
3. record source cases and evidence count;
4. get human approval;
5. write the update to `02_knowledge_base/00_indices/skill_update_log.md`.

Do not treat a mock-judging pass alone as approval to update `SKILL.md`.
