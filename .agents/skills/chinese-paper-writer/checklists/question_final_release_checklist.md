# Question Final Release Checklist

Use this checklist after the question section and evidence packet have passed
content review and before entering the next question.

## Model and evidence

- [ ] The accepted model is the current-best baseline among candidates actually tested.
- [ ] Candidate comparison, failures, and fallback trigger are preserved.
- [ ] The problem-specific writing profile is accepted.
- [ ] Model derivation and algorithm explanation pass the depth test.
- [ ] Every main claim maps to formulas, data, code, figures, tables, or references.
- [ ] The downstream input-output contract is versioned.

## Paper artifacts

- [ ] If a required authoring, formula, rendering, OCR, or compilation dependency is missing, the user was told what is missing, what quality or reproducibility it affects, and the installation cost/risk before any substitute was used.
- [ ] No lower-quality substitute was adopted solely to keep the workflow running; an equivalent or higher-quality existing backend may be used only after its output is verified.
- [ ] The final DOCX exists and all pages have passed render/visual review.
- [ ] The selected Word formula backend state is recorded and follows `references/word_formula_backend_policy.md`.
- [ ] The DOCX contains editable equation objects; expected OMML/MathType object counts and residual TeX-placeholder counts have been checked.
- [ ] MathType is not labeled the unified automated backend unless the batch conversion, editability, Word-native render, semantic-parity and repeatability gate has passed.
- [ ] LibreOffice rendering, when used, is recorded as a secondary check rather than proof of Word/MathType editability or Word-native layout parity.
- [ ] The final TeX exists and compiles without unresolved errors.
- [ ] The compiled PDF exists and all pages have passed visual review.
- [ ] DOCX and TeX/PDF have the same headings, equations, figures, tables, numerical claims, references, and conclusion boundaries.
- [ ] No placeholder text, missing figure, stale number, or unaccepted tracked change remains.

## Figures and tables

- [ ] Each included figure has one canonical final design.
- [ ] Required PDF/SVG/PNG exports encode the same design and labels.
- [ ] The final figure is readable at actual paper width and when transferred to a teammate.
- [ ] Dense figures have been redesigned or split at the canonical level rather than patched with a separate messaging version.
- [ ] Every figure and table is explained and traceable to code/data.

## Code, results, and audit

- [ ] Core code and exact run commands are included or mapped by canonical path and hash.
- [ ] Key results and environment records are included.
- [ ] Constraint, sanity, sensitivity, and reproducibility audits required by this question have passed.
- [ ] The question delivery manifest is complete.
- [ ] The package status and superseded versions are recorded.

## Human gate

- [ ] The reviewer received a complete list of final artifacts.
- [ ] The reviewer explicitly accepted the package.
- [ ] The question is marked `frozen_baseline` only after acceptance.
- [ ] Work on the next question has not started before this gate passed.
