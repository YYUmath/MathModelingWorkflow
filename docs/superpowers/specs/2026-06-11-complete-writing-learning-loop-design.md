# Complete Writing Learning Loop Design

- Date: 2026-06-11
- Scope: excellent-paper writing analysis, reusable strategy deposition, competition-paper drafting, comparative review, and evidence-based Skill evolution.
- Status: approved by user.

## 1. Problem

The current workflow can produce readable and evidence-aware Chinese mathematical-modeling prose, but most controls are negative gates:

- avoid unsupported claims;
- preserve question-level structure;
- include evidence packages;
- follow contest templates.

These controls prevent obvious failure, but they do not systematically teach how excellent papers organize sections, assign paragraph roles, advance sentence groups, place figures and tables, or convert results into concise conclusions.

Existing excellent-paper training mainly deposits:

- whole-paper modeling pipelines;
- abstract-writing patterns;
- presentation notes;
- isolated writing cards.

It does not yet form a complete path from source-paper writing analysis to reusable writing decisions in a new paper.

## 2. Goal

Build a complete writing learning loop:

```text
official excellent paper
-> writing anatomy
-> cross-case strategy deposition
-> strategy retrieval for the current section
-> section blueprint
-> paragraph-role drafting
-> reverse-outline and comparative review
-> pressure test
-> evidence-based Skill evolution
```

The loop should improve structure and expression without copying source wording, fabricating evidence, or promoting one-paper preferences into universal rules.

## 3. Non-Goals

This design does not:

1. create a separate writing Skill that duplicates `chinese-paper-writer`;
2. treat elegant wording as more important than modeling correctness;
3. copy excellent-paper sentences, paragraph text, numbers, or claims;
4. use a mechanical score as proof of writing quality;
5. automatically promote a single source-paper pattern into `SKILL.md`;
6. replace human review of high-priority sections.

## 4. Responsibility Boundaries

### 4.1 `case-study-analyzer`

Owns source-paper writing anatomy.

It should identify:

- whole-paper narrative architecture;
- section sequence and section jobs;
- paragraph roles and progression;
- recurring sentence-group moves;
- figure/table insertion logic;
- result-to-conclusion transitions;
- effective and ineffective expressions;
- transferable and non-transferable writing choices.

It must analyze strategy rather than copy prose.

### 4.2 `knowledge-card-builder`

Owns reusable writing-strategy deposition.

Writing strategy cards should record:

- strategy level: whole paper, section, paragraph, sentence group, or evidence placement;
- rhetorical job;
- trigger conditions;
- input evidence required;
- reusable move sequence;
- unsuitable conditions;
- source cases and evidence count;
- maturity;
- blind-imitation risk;
- validation or pressure-test status.

One source case normally remains a candidate. Repeated cross-case evidence is required before a pattern becomes a stable writing reference or checklist rule.

### 4.3 `chinese-paper-writer`

Owns writing-time retrieval and application.

Before drafting a section, it should:

1. identify the section's modeling and rhetorical job;
2. retrieve only relevant writing strategies;
3. create a section writing blueprint;
4. assign every paragraph a role;
5. map claims to evidence;
6. draft paragraph by paragraph;
7. reverse-outline the result;
8. compare against relevant excellent-paper strategies;
9. revise weak structure or expression before human review.

## 5. Writing Strategy Model

Reusable writing knowledge is divided into four levels.

| Level | Main question | Example |
|---|---|---|
| Whole-paper architecture | How does the paper build and close its argument? | mechanism evaluator before optimizer |
| Section structure | What sequence lets this section complete its job? | decision basis -> indicator -> strategy table -> uncertainty check |
| Paragraph role | What single message should this paragraph deliver? | explain why Spearman is selected after normality testing |
| Sentence-group move | How should several sentences advance one claim? | state result -> compare baseline -> explain implication -> state boundary |

Language learning should focus on rhetorical moves rather than decorative phrases.

## 6. Writing Anatomy Output

Every selected excellent-paper analysis should produce a writing anatomy section containing:

1. paper-level argument map;
2. section-role table;
3. representative paragraph-role map;
4. sentence-group move patterns;
5. figure/table placement map;
6. transition and result-interpretation patterns;
7. weak or risky expressions;
8. candidate writing strategy cards.

OCR-derived wording must not be treated as an exact language exemplar. OCR is sufficient for structural analysis only when extraction confidence is recorded.

## 7. Writing-Time Output

Before prose drafting, each major paper section should have a writing blueprint:

```text
section job
-> reader question
-> controlling claim
-> paragraph-role sequence
-> evidence assigned to each paragraph
-> figure/table insertion point
-> transition to the next section
-> conclusion boundary
```

Each drafted paragraph should be reviewable through:

- role;
- controlling sentence;
- evidence or explanation;
- relation to the previous paragraph;
- relation to the next paragraph;
- unsupported or overstated claims.

## 8. Review And Feedback Loop

Review has four gates:

1. **Completeness gate:** required writing-learning artifacts and fields exist.
2. **Evidence gate:** every claim and writing strategy has traceable evidence.
3. **Comparative gate:** the draft is compared with relevant excellent-paper strategies, not exact wording.
4. **Human quality gate:** structure, naturalness, information density, and persuasiveness are judged by a human reviewer.

Mechanical audits may check missing fields, forbidden copy-oriented instructions, and invalid maturity promotion. They must explicitly state that they cannot establish actual prose quality.

## 9. Pressure Testing

The first pressure test uses the existing official excellent-paper corpus across multiple task chains:

- mechanism and dynamic simulation;
- geometry and adjustment;
- classification and compositional data;
- mechanism-driven design optimization;
- route planning;
- data analysis and decision;
- long-chain geometry;
- production decision under uncertainty;
- multi-period crop planning.

The test should verify that the loop can distinguish different section structures rather than force one universal template.

For selected sections, compare:

- baseline readable draft;
- strategy-guided draft;
- structural gains;
- language gains;
- remaining evidence gaps;
- patterns that should not be generalized.

## 10. Skill Evolution Rule

Writing knowledge follows this maturity path:

```text
single-case observation
-> candidate writing strategy card
-> cross-case comparison
-> pressure-tested reference pattern
-> checklist or template update
-> concise SKILL.md rule only after stable repeated evidence
```

Every promotion must record source cases, evidence count, pressure-test result, risk, and human approval.

## 11. File Layout

Primary Skill changes:

```text
.agents/skills/case-study-analyzer/
  references/excellent_paper_writing_anatomy.md
  templates/writing_anatomy_section_template.md

.agents/skills/knowledge-card-builder/
  references/writing_strategy_card_maturity.md
  templates/writing_strategy_card_template.md
  checklists/writing_strategy_card_checklist.md

.agents/skills/chinese-paper-writer/
  references/competition_paper_structure_and_paragraph_moves.md
  references/competition_chinese_rhetorical_moves.md
  references/excellent_paper_strategy_retrieval_and_localization.md
  templates/section_writing_blueprint.md
  templates/paragraph_revision_packet.md
  templates/excellent_paper_comparative_review.md
  checklists/section_structure_language_review_checklist.md
  scripts/audit_writing_learning_artifact.py
```

Knowledge-base outputs:

```text
02_knowledge_base/06_general_presentation/
  excellent_paper_writing_strategy_registry.md
  complete_writing_learning_loop_pressure_test_2026-06-11.md
```

Existing index and update log files should be updated without rewriting unrelated entries.

## 12. Success Criteria

The first implementation is successful when:

1. excellent-paper case studies have an explicit writing-anatomy contract;
2. writing strategy cards have a reusable schema and maturity boundary;
3. `chinese-paper-writer` requires a section blueprint before major-section drafting;
4. paragraph-role drafting and reverse outlining are explicit;
5. comparative review checks strategy use without encouraging copying;
6. a mechanical audit catches incomplete loop artifacts and invalid stable-pattern claims;
7. the cross-type pressure-test report shows where one writing structure works and where it must change;
8. repository routing and update logs expose the new capability.
