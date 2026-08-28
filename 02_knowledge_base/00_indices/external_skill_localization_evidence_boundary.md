# External Skill Localization Evidence Boundary

- Created: 2026-05-26
- Scope: `nature-figure`, `nature-polishing`, and `research-paper-writing` in this repository.
- Purpose: define what evidence is still needed before external-skill ideas can become project support-layer proposals.
- Boundary: this file does not modify external Skills or project Skills.

## 1. Current Integration Decision

| External capability | Current role | Primary project filter | Current level |
|---|---|---|---|
| `nature-figure` | high-quality scientific figure foundation | `visualization-designer` must enforce competition conclusion support and reproducibility | localized reference candidate |
| `nature-polishing` | academic English and argument polish | `chinese-paper-writer` must enforce Chinese competition style and traceable claims | localized reference candidate |
| `research-paper-writing` | paper architecture, paragraph flow, claim-evidence review | `model-validity-auditor` and `chinese-paper-writer` must prevent unsupported conclusions | integrated support Skill with boundary |

## 2. Evidence Needed

| Evidence type | Required samples | Acceptance condition |
|---|---|---|
| figure localization | WZU2026 figure evidence map plus one CUMCM official-source figure/table case | external figure advice is converted into claim-evidence contract |
| abstract localization | WZU2026 abstract distillation plus CUMCM 2024 A or 2023 C abstract card | external writing advice is filtered through competition abstract requirements |
| paragraph/claim review | one final audit or paper revision sample | every claim remains tied to data, formula, output, figure, table, or citation |
| rejection example | at least one external suggestion rejected for contest mismatch | boundary is proven, not just stated |

## 3. Adopt-Reject Matrix

| External suggestion type | Adopt when | Reject when |
|---|---|---|
| Nature-style figure polish | it improves evidence clarity without hiding model assumptions | it becomes decorative or reduces reproducibility |
| high-impact-paper narrative flow | it clarifies problem contradiction, model chain, and evidence | it invents novelty or overstates contribution |
| research-paper abstract structure | it helps claim-evidence compression | it conflicts with Chinese competition requirements or required problem answers |
| reviewer-facing limitation language | it makes assumptions and boundaries clearer | it weakens necessary mathematical definition or result reporting |

## 4. Do-Not-Upgrade Boundary

Do not:

1. replace `visualization-designer` with `nature-figure`;
2. replace `chinese-paper-writer` with `nature-polishing`;
3. replace final validity audit with `research-paper-writing`;
4. copy external examples into competition papers;
5. update `SKILL.md` based on external style alone.

## 5. Next Completion Task

Build three localization examples:

1. WZU2026 Pareto/interval/robustness evidence stack as a figure localization case;
2. WZU2026 after-body abstract distillation as a writing localization case;
3. one CUMCM official-source presentation note as a rejection/adoption boundary case.

## 6. Completed Localization Examples

The first localization example set is recorded in:

```text
02_knowledge_base/00_indices/external_skill_localization_examples_2026-05-26.md
```

Current decision: sufficient for a support-layer reference proposal in `external-skill-integrator`; still insufficient for `SKILL.md` changes or replacement of project Skills.

## 7. 2026-08-28 Latest-Upstream Localization Decision

The user explicitly authorized retrieval of the latest `Yuan1z0825/nature-skills` release and workflow adaptation. The verified source snapshot and the full adopt/retain/reject decision are recorded in:

```text
02_knowledge_base/00_indices/nature_skills_latest_integration_2026-08-28.md
```

This promotes only two localized support layers into the active workflow:

1. `nature-figure` principles for figure contracts, role-differentiated multi-panel evidence, and rendered final-PDF QA through `visualization-designer`;
2. `nature-polishing` principles for diagnostic revision order, whole-paper consistency sweeps, and rendered-layout inspection through `chinese-paper-writer`.

It does **not** replace either project Skill, activate the entire upstream package, import upstream visual assets as paper material, or convert Nature journal conventions into competition requirements. Missing dependencies remain a user-notification gate before installation or substitute selection.
