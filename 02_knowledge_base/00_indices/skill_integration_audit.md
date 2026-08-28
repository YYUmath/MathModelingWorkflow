# Skill Integration Audit

This file records external Skill imports and the routing decisions used to prevent duplicated or conflicting workflows.

## 2026-05-13 Research Paper Writing Skills

### Source

- GitHub repository: `https://github.com/Master-cai/Research-Paper-Writing-Skills`
- Local source copy: `99_external/skill_sources/Research-Paper-Writing-Skills/`
- Imported project Skill: `.agents/skills/research-paper-writing/`
- Upstream package: `research-paper-writing`
- License: MIT, according to the source repository `LICENSE`
- Attribution note: the source README credits Prof. Peng Sida's open research-writing notes as the primary writing-knowledge source.

### Source Capability Summary

| Source Skill | Main capability | Main references |
|---|---|---|
| `research-paper-writing` | English research-paper writing, reviewer-facing structure, paragraph flow, section logic, claim-evidence mapping, and self-review | `abstract.md`, `introduction.md`, `related-work.md`, `method.md`, `experiments.md`, `conclusion.md`, `paper-review.md`, `does-my-writing-flow-source.md`, `examples/` |

### Existing Skill Overlap

| Existing Skill | Overlap | Decision |
|---|---|---|
| `chinese-paper-writer` | Paper section writing, conclusion support, evidence traceability | Keep `chinese-paper-writer` as the primary Chinese mathematical modeling paper Skill. Use `research-paper-writing` only as a supplementary English research-paper structure reference. |
| `nature-polishing` | English academic polishing, paper architecture, section moves, phrase-level style | Keep `nature-polishing` for Nature-leaning English polish and phrase/style support. Use `research-paper-writing` when the task is ML/CV/NLP-style reviewer-facing structure, paragraph flow, or claim-evidence self-review. |
| `model-validity-auditor` | Claim support and overclaim risk | Keep `model-validity-auditor` as the final mathematical modeling validity gate. `research-paper-writing` cannot approve unsupported model conclusions. |
| `visualization-designer` | Figure/table presentation | Keep `visualization-designer` as the primary mathematical modeling figure/table Skill. `research-paper-writing` can provide reviewer-facing visual presentation heuristics only. |

### Routing Policy

1. For Chinese mathematical modeling papers, call `chinese-paper-writer` first.
2. For Nature-leaning English scientific polish, call `nature-polishing` first.
3. For English research manuscript sections, especially Abstract, Introduction, Method, Experiments, Conclusion, claim-evidence mapping, paragraph flow, or self-review, call `research-paper-writing`.
4. For mathematical modeling project conclusions, `research-paper-writing` must not replace formula, data, code, figure, table, or citation traceability checks.
5. Do not use `research-paper-writing` to invent novelty, data, results, references, or evaluation claims.

### Integration Actions

| Target | Action | Reason |
|---|---|---|
| `.agents/skills/research-paper-writing/` | Added as a project Skill | The source package is a complete, standalone writing workflow with its own section references. |
| `.agents/skills/research-paper-writing/SKILL.md` | Added project integration boundary | Prevents conflict with `chinese-paper-writer` and `nature-polishing`. |
| `AGENTS.md` | Added external Skill routing rule | Makes project-wide routing explicit. |
| `02_knowledge_base/00_indices/skill_update_log.md` | Added update log entry | Preserves traceability and approval record. |

### Do-Not-Merge Decisions

| Candidate merge | Decision | Reason |
|---|---|---|
| Merge into `chinese-paper-writer` | Do not merge | The source Skill is English research-paper oriented and would blur Chinese mathematical modeling paper rules. |
| Merge into `nature-polishing` | Do not merge | `nature-polishing` is broader Nature-style polishing; the imported Skill has a distinct reviewer-facing ML/CV/NLP writing workflow. |
| Replace existing paper-writing workflow | Do not replace | Existing modeling workflow has stricter traceability, reproducibility, and competition-paper constraints. |

### Residual Risks

- The imported Skill is optimized for research manuscripts, not mathematical modeling contest papers.
- Some examples are ML/CV/NLP-oriented and may not transfer to operations research, prediction, or evaluation-modeling papers without adaptation.
- The source repository is also stored as a plain snapshot under `99_external/skill_sources/Research-Paper-Writing-Skills/`; its nested `.git` metadata was removed during integration so the outer repository can track it as ordinary files.
- The pre-existing external source at `99_external/skill_sources/external_skills/` was retained as an ordinary snapshot at the time of the 2026-05-13 integration, then removed on 2026-08-28 after the user authorized replacement by the versioned `nature-skills-upstream-2026-08-28` snapshot. This avoids parallel Nature Skills source versions.

## 2026-05-26 External Skill Localization Boundary

This entry records the next training-deposition step for external Skills. It does not approve any Skill edits.

Boundary file:

```text
02_knowledge_base/00_indices/external_skill_localization_evidence_boundary.md
```

| External capability | Current role | Project filter | Upgrade status |
|---|---|---|---|
| `nature-figure` | scientific figure evidence and QA foundation | `visualization-designer` must enforce conclusion support and reproducibility | no Skill update |
| `nature-polishing` | academic language and argument polishing | `chinese-paper-writer` must enforce Chinese competition style and traceability | no Skill update |
| `research-paper-writing` | research paper structure and claim-evidence flow | `model-validity-auditor` must reject unsupported model claims | no Skill update |

Evidence required before any support-layer proposal:

1. WZU2026 figure evidence map as a localized figure case.
2. WZU2026 after-body abstract distillation as a localized writing case.
3. At least one CUMCM official-source presentation note showing adoption and rejection decisions.
4. One explicit rejected external suggestion because it conflicts with competition style, evidence traceability, or reproducibility.

Do not update `SKILL.md`, create a new Skill, or replace project Skills with external Skills from the current evidence. External ideas remain useful only through the project filters recorded above.

### 2026-05-26 Evidence Completion

Localization examples are now recorded in:

```text
02_knowledge_base/00_indices/external_skill_localization_examples_2026-05-26.md
```

This is enough for an `external-skill-integrator` support-layer reference proposal after human approval. It is still not enough to change `SKILL.md` or alter routing precedence.

## 2026-08-28 Latest Nature Skills Update

### Source

- GitHub repository: `https://github.com/Yuan1z0825/nature-skills`
- Resolved upstream commit: `bd4e415c1dcaf6df4ca701f8f8492a97e4b49921` (2026-08-28)
- Local plain-source snapshot: `99_external/skill_sources/nature-skills-upstream-2026-08-28/`
- License: Apache License 2.0, retained in the snapshot.
- User authorization: explicit request to retrieve the latest Nature Skills from GitHub and adapt them into the workflow.

### Audit and integration decision

| Capability family | Decision | Integration boundary |
|---|---|---|
| `nature-figure` figure contract, evidence hierarchy, multi-panel role design, rendered-PDF QA | Adopt with guardrails | `visualization-designer` remains the entry/final gate; no separate teammate figure, no dependency assumption, and no AI graphic as data evidence. |
| `nature-polishing` section-aware diagnosis, revision priority, consistency sweep, rendered layout inspection | Adopt with guardrails | `chinese-paper-writer` remains the entry/final gate; preserve Chinese contest structure and reconstructible model/algorithm detail. |
| `nature-shared`, upstream routers, automated QA implementations | Reference layer | Kept in the source snapshot; use on demand after compatibility and dependency checks. |
| Other upstream research, citation, literature, review, response, proposal, presentation, patent, data and statistics Skills | On-demand reference layer | Mapped to their owning project Skills; no automatic contest workflow entry, and live-contest source restrictions continue to govern. |

### Project changes

- Added `.agents/skills/visualization-designer/references/nature_figure_2026_08_28_localization.md` and linked it from the active skill.
- Added `.agents/skills/chinese-paper-writer/references/nature_polishing_2026_08_28_localization.md` and linked it from the active skill.
- Added rendered-PDF figure QA and whole-paper consistency/layout-review checks to the project checklists.
- Added the detailed integration record `02_knowledge_base/00_indices/nature_skills_latest_integration_2026-08-28.md`.
- Linked the literature, citation, data/statistics, experiment-log, and reviewer-reference routing into the relevant project Skills without changing their final authority.

### Do-not-merge decision

Do not overwrite the current project Skills with upstream routers. The upstream package contains journal-targeted rules, optional backend preference state, AI-schematic routes, and research-manuscript modules that are not automatically compatible with Chinese mathematical-modeling competitions. The adaptation is deliberately capability-level, traceable, and reversible.

### 2026-08-28 Secondary-capability integration

The user subsequently authorized consideration of the other Nature Skills. The
second integration pass converts the transferable parts of literature search,
paper reading, citation verification, data/statistics/experiment records,
reviewer issue discovery, and PPT derivation into localized support references.
The exact decision matrix is:

```text
02_knowledge_base/00_indices/nature_skills_secondary_capability_integration_2026-08-28.md
```

It does not create parallel Skills or a duplicate model-selection workflow.
