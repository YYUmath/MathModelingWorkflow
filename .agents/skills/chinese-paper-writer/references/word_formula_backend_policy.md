# Word Formula Backend Policy

## Current decision

Use `LaTeX semantic source + Word native editable OMML` as the default automated
Word formula path. MathType may be used manually for individual formulas, but
it is not the unified automated backend at present.

This decision is evidence-based:

- the APMCM 2026 B batch MathType trial produced zero MathType OLE objects and
  left the TeX input as plain text;
- MathType/Word automation caused long blocking and, in another project,
  Visual Basic error dialogs during whole-document conversion;
- the existing OMML path produced countable editable objects and retained a
  LaTeX semantic source, and project packages passed semantic checks;
- the failure is an automation/reproducibility issue, not a statement that
  manually edited MathType formulas are visually inferior.

## Backend acceptance gate

Do not promote MathType to the unified automated backend until one representative
formula-rich question document passes all of the following:

1. Batch conversion finishes without dialog, timeout or manual intervention.
2. The document contains the expected nonzero number of MathType equation
   objects and no residual TeX placeholders.
3. Inline and display formulas can be reopened and edited in Word/MathType.
4. Equation numbering, alignment, fonts, line breaks and page layout survive a
   save-close-reopen cycle.
5. Word-native PDF export completes and every page passes visual review.
6. Formula semantics match the canonical LaTeX source.
7. A second run reproduces object counts and rendered output without stale state.

Only after this gate and human approval may the shared policy be changed.

## Project-level selection

Record one of these states in every question delivery manifest:

- `editable_omml_accepted`: automated default; LaTeX is canonical semantic source;
- `mathtype_manual_allowed`: selected formulas may be manually refined, with
  page and semantic review;
- `mathtype_automation_candidate`: trial only, not final delivery;
- `mathtype_automation_accepted`: allowed only after the acceptance gate;
- `blocked_missing_or_unstable_backend`: stop and ask the user before installing
  dependencies or using another backend.

Do not mix OMML and MathType objects silently. If mixed objects are necessary,
list their counts and reasons and verify both editing paths.

## LibreOffice boundary

LibreOffice may be an optional secondary rendering check, but it does not prove
Word/MathType editability or Word-native layout parity. Do not install it solely
to solve a MathType automation problem, and do not substitute its rendering for
the required Word-native review when the final artifact targets Microsoft Word.

If Word-native rendering, MathType, OMML conversion or another necessary backend
is missing or unstable, report the quality impact and installation/repair cost
to the user before taking action or adopting a substitute.

