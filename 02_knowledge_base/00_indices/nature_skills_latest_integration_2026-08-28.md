# Latest Nature Skills Integration Decision (2026-08-28)

## Scope and source verification

- User request: retrieve the latest GitHub version of Nature Skills and adapt it to the mathematical-modeling workflow.
- Upstream repository: `https://github.com/Yuan1z0825/nature-skills`.
- Resolved commit: `bd4e415c1dcaf6df4ca701f8f8492a97e4b49921`, dated 2026-08-28.
- Local plain-source snapshot: `99_external/skill_sources/nature-skills-upstream-2026-08-28/`.
- License retained: Apache-2.0.
- Integration method: upstream snapshot plus a targeted capability audit; no external example, result, prompt, or journal rule is treated as contest evidence.
- Version hygiene: the previous duplicate upstream snapshot `99_external/skill_sources/external_skills/` was removed after this adaptation, so this is the only retained Nature Skills source snapshot.

## Audit conclusion

The upstream package is substantially broader than the active competition support layer. Its strongest transferable changes are: (1) static/dynamic routing, (2) pre-plot figure contract and rendered-PDF QA, (3) multi-panel evidence roles, (4) whole-paper consistency sweep, (5) section-aware diagnosis before sentence polishing, and (6) rendered LaTeX-layout review.

These capabilities improve rigor only after localization. They cannot replace the project’s official-source rules, question-level model evidence, reproducibility requirements, human acceptance gate, Chinese contest template, or final validity audit.

## Adopt / retain-external matrix

| Upstream capability | Decision | Project landing point | Reason and boundary |
|---|---|---|---|
| `nature-figure` contract, evidence architecture, final-PDF QA | Adopt with guardrails | `visualization-designer` and `references/nature_figure_2026_08_28_localization.md` | Improves figure planning and rendered QA; competition claim-evidence and one-canonical-final-design rules remain controlling. |
| `nature-figure` Python/R router and automated QA scripts | Retain as optional upstream support | Source snapshot; localization reference | Do not force a new backend or assume unverified QA dependencies. Use only in a compatible, already-approved environment. |
| `nature-figure` OpenRouter graphical-abstract route | Reject for final evidence; limited draft-only reference | Localization reference | An AI graphic cannot establish a quantitative result or unverified mechanism. |
| `nature-polishing` diagnostic order, section-aware routing, consistency sweep, layout inspection | Adopt with guardrails | `chinese-paper-writer` and `references/nature_polishing_2026_08_28_localization.md` | Reinforces paragraph/evidence discipline while retaining Chinese competition architecture. |
| `nature-polishing` Nature journal/corpus rules and English phrase guidance | Retain as reference only | Source snapshot | Not official CUMCM/APMCM requirements and cannot displace model-detail needs. |
| `nature-shared` support content | Reference layer | Source snapshot | Provides shared upstream foundations. It has no direct competition trigger or required active installation. |
| `nature-writing`, `nature-reviewer`, `nature-response` | Reference layer | `chinese-paper-writer`, `model-validity-auditor` | May inform structure, consistency review, and issue discovery; it cannot displace Chinese contest writing or human acceptance. |
| `nature-academic-search`, `nature-citation`, `nature-ref-verifier`, `nature-downloader`, `nature-literature-pipeline`, `nature-reader`, `nature-paper-card` | Reference layer | `problem-understanding-researcher`, `case-study-analyzer` | May inform search design, reading records, source attribution, and verification, subject to official-source and live-contest restrictions. |
| `nature-data`, `nature-statistics`, `nature-experiment-log` | Reference layer | `code-reproduction-orchestrator`, `model-feasibility-tester`, `model-validity-auditor` | May inform data provenance, comparison reporting, uncertainty, and experimental records; project reproducibility contracts remain controlling. |
| `nature-image2ppt`, `nature-paper2ppt` | Reference layer | `visualization-designer` when a separately requested presentation is in scope | May inform derived presentation assets; they do not change final paper figures. |
| `nature-paper-to-patent`, `nature-proposal-writer` | Reference layer, non-default | Source snapshot | Available for a future explicitly scoped patent/proposal task, but not part of a competition-paper route. |

## Active workflow changes

1. Add a final-rendered-PDF review gate for multi-panel figures: panel alignment decision, collision/clipping/text review, and a documented dependency limitation if automated QA cannot run.
2. Add a whole-paper consistency sweep: variables, units, sample definitions, scenarios, metrics, precision, comparative qualifiers, and cross-format parity.
3. Add an explicit layout evidence rule: inspect rendered pages before and after a TeX layout change.
4. Keep one canonical final figure for paper and teammate transfer; no separate messaging figure.
5. Preserve missing-dependency policy: report a necessary dependency and its quality/reproducibility impact before installation; do not silently substitute a lower-quality path.

## Rejected transfer examples

- Replacing `visualization-designer` with `nature-figure`: rejected because competition figures must be conclusion-linked, reproducible, and adapted to Chinese paper conventions.
- Replacing `chinese-paper-writer` with `nature-polishing`: rejected because competition papers require explicit question-by-question model construction and accepted Chinese writing strategy.
- Treating an upstream visual asset or AI graphic as model evidence: rejected because it lacks project data/code provenance.
- Applying a Nature journal word count, display budget, or English section split as a contest rule: rejected because it is target-journal-specific, not official competition guidance.

## Required use sequence after this update

```text
problem-specific evidence and official contest requirements
-> visualization-designer / chinese-paper-writer
-> applicable localized Nature support rule
-> model-validity and artifact/format checks
-> human acceptance
```

The sequence is deliberately not `Nature skill -> paper`. External guidance improves presentation and review discipline but has no authority to invent model content or certify a question package.

## Whole-package reference routing

The full upstream package is deliberately usable as an **on-demand reference
library**, rather than being treated as a single monolithic Skill. Select the
component by the current task, then return to the project Skill that owns the
deliverable:

| Current workflow need | Upstream components to consult | Owning project Skill and non-negotiable boundary |
|---|---|---|
| Authoritative background search and literature reading | `nature-academic-search`, `nature-reader`, `nature-paper-card`, `nature-literature-pipeline`, `nature-downloader` | `problem-understanding-researcher`; live-contest search restrictions and source records apply. |
| Citations, attribution, and reference verification | `nature-citation`, `nature-ref-verifier` | `problem-understanding-researcher` / `case-study-analyzer`; cite verified primary or official sources, never inferred references. |
| Data organization, statistical communication, and experiment logs | `nature-data`, `nature-statistics`, `nature-experiment-log` | `code-reproduction-orchestrator` / `model-feasibility-tester`; preserve project data-model-result contracts and do not fabricate tests. |
| Chinese competition text, English draft support, self-review, and revision response | `nature-polishing`, `nature-writing`, `nature-reviewer`, `nature-response` | `chinese-paper-writer` / `model-validity-auditor`; preserve model reconstructibility, official guidance, and human acceptance. |
| Paper figures, visual QA, and a separately requested presentation | `nature-figure`, `nature-image2ppt`, `nature-paper2ppt` | `visualization-designer`; only one canonical final paper figure, with reproducible source and evidence role. |
| Patent or proposal material explicitly requested later | `nature-paper-to-patent`, `nature-proposal-writer` | No default contest route; create a dedicated task profile first. |

For every use, record the upstream component, the specific practice borrowed,
the project evidence used, and any rejected practice in the active audit or
AI-usage record. This makes broad learning possible without silently importing
foreign assumptions.

The detailed secondary-capability decisions and project landing files are in
`02_knowledge_base/00_indices/nature_skills_secondary_capability_integration_2026-08-28.md`.

## Verification plan

- Confirm source snapshot commit and absence of nested Git metadata.
- Verify new localization references are linked from the active Skills.
- Run a lightweight content/reference audit and `git diff --check` on files touched by this update.
- Do not install or run the upstream automated PDF QA tools in this update: their runtime requirements have not been verified for this repository, and no active figure requires the tool execution now.
