# External Skill Localization Examples

- Created: 2026-05-26
- Purpose: provide adoption/rejection examples before external-skill ideas are proposed for Skill support-layer updates.
- Boundary: examples only; no external Skill or project Skill file is modified here.

## 1. Adoption Examples

| External source | Project case | External idea | Competition-style adaptation | Evidence |
|---|---|---|---|---|
| `nature-figure` | WZU2026 A | define figure conclusion and evidence logic before plotting | convert to figure/table claim-evidence map with data source, code path, supported conclusion, and boundary | `04_projects/WZU2026_A_EV_Battery/09_audit/figure_table_claim_evidence_map_2026-05-26.md` |
| `nature-polishing` | WZU2026 A | write for reader logic rather than draft chronology | use after-body abstract distillation, but keep scenario boundaries and evidence claims explicit | `02_knowledge_base/02_knowledge_cards/writing/WZU2026_A_after_body_abstract_distillation.md` |
| `research-paper-writing` | cross-case abstract review | sentence-level claim-evidence mapping | require each abstract sentence to map to model, result, validation, or source evidence | `02_knowledge_base/02_knowledge_cards/writing/cross_case_abstract_claim_evidence_failure_patterns.md` |

## 2. Rejection Examples

| External suggestion type | Rejection reason | Project rule |
|---|---|---|
| Nature-style visual polish without producing code | figure may look professional but cannot be reproduced or tied to a conclusion | every figure/table must have producing code or data source |
| research-paper novelty framing | competition papers should not invent novelty claims or overstate method contribution | describe problem fit, model chain, evidence, and limitations |
| broad academic hedging that removes required answer | contest papers must still answer the original problem concretely | keep result tables and final recommendations traceable |
| section flow copied from English research papers | Chinese mathematical modeling papers have fixed sections and competition expectations | `chinese-paper-writer` remains the final style gate |

## 3. Support-Layer Readiness

The external-skill localization evidence is now sufficient for a support-layer reference proposal in `external-skill-integrator`.

It is not sufficient for:

1. replacing project Skills;
2. editing `SKILL.md`;
3. treating Nature-style figures or English research-paper prose as defaults.

The WZU project entries are localization and evidence-chain examples only.
They are not excellent-paper language sources and do not count as positive
language evidence.
