# Nature Polishing 2026-08-28 Localization for Chinese Mathematical Modeling Papers

## Source and status

- Upstream: `Yuan1z0825/nature-skills`, commit `bd4e415c1dcaf6df4ca701f8f8492a97e4b49921` (2026-08-28).
- Local immutable source snapshot: `99_external/skill_sources/nature-skills-upstream-2026-08-28/`.
- Source license: Apache-2.0; retain upstream attribution.
- Integration level: active **support-layer rules** for `chinese-paper-writer`; they do not replace the competition-paper writing profile, official guidance, or validity audit.

## What is adopted

1. **Diagnose before polishing.** Revise in the order `task/section job -> paragraph logic -> claim-evidence-boundary -> sentence expression`. Do not use fluent wording to cover an incomplete derivation, unsupported result, or missing limitation.
2. **Section-aware writing.** Identify the mathematical task and the reader question before selecting an internal subsection sequence. Apply a question-specific writing profile rather than a universal model-section template.
3. **Whole-paper consistency sweep.** Before acceptance, check variables, units, data subsets, scenario names, metrics, numerical precision, figures/tables, comparison language, and conclusion scope across questions and across DOCX, TeX, and PDF.
4. **Main-text discipline.** Compression is a quality action only when it removes duplicated explanation while preserving the shortest sufficient chain of model construction, algorithm action, result evidence, interpretation, and boundary.
5. **Rendered-layout review.** For a layout request, compile/render and inspect the pages before and after revision. Do not infer page quality from source text alone.

## Competition localization rules

1. `chinese-paper-writer` remains the entry point and final gate. The active contest template, problem statement, accepted model evidence, official guidance, and question-level human review determine the formal text.
2. The team’s accepted progressive data-question rhythm remains available: begin from target, basis, inherited result, or mathematical object; then advance through real modeling steps. It is not a Nature rule, a universal paragraph order, or a substitute for a task-specific writing profile.
3. Do not apply English journal conventions mechanically to Chinese competition writing. In particular, do not delete necessary formula derivation, algorithm initialization/constraint handling, model-selection comparison, result table interpretation, or question-to-question transfer merely to make prose shorter.
4. Nature-portfolio journal requirements, corpus-derived rhetorical patterns, and phrase-level style are references, not CUMCM/APMCM rules. Official contest requirements and traceable mathematical evidence take precedence.
5. For abstracts, preserve the current team requirement: one evidence-weighted paragraph for each top-level question as appropriate; explain the concrete mathematical object, solving action, principal result, and result meaning rather than listing model names or opening every paragraph with a conclusion.

## Release sweep

Before human review of a full question package or whole paper, verify:

| Sweep | Questions to answer |
|---|---|
| Object naming | Does one real object/variable/indicator have one stable name and unit? |
| Evidence | Does every claim still point to a formula, data result, code output, figure/table, or verified reference? |
| Numerical claims | Are precision, scenario, comparison baseline, and applicability condition consistent? |
| Narrative | Does each paragraph answer its planned reader question and hand off the exact output needed later? |
| Layout parity | Do Word, TeX, PDF, figures, tables, equations, and references express the same accepted content? |

## Do not adopt by default

- Nature-style English sentence-length limits as Chinese writing rules.
- Nature-specific Results/Discussion divisions where a competition question needs integrated model-result interpretation.
- Journal-targeted language, citation, or figure-layout rules as contest format requirements.
- Any wording improvement that causes the model, algorithm, result basis, or limitation to become less reconstructible.
