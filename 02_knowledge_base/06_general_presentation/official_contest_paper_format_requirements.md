# Official Contest Paper Format Requirements

## Purpose

Use this reference to separate mandatory contest submission rules from optional writing
and typesetting preferences. Always re-check the current-year official notice before
submission. A previous-year template is evidence of structure, not proof of current-year
compliance.

## Source Review

| Contest | Official source | Source type | Authority | Review conclusion |
|---|---|---|---|---|
| CUMCM | `https://www.mcm.edu.cn/` and the current-year official problem package | Official format specification and bundled `formatYYYY.doc` | high | Treat the current-year specification and bundled format file as mandatory submission constraints. Do not invent a universal font,字号, or typesetting rule when the official specification does not require one. |
| APMCM | `https://www.apmcm.org/` official contest notices, problem package, and template-download page | Officially hosted submission instructions and reference templates | high for submission rules; medium for template styling | Treat submission instructions as mandatory. Treat hosted Word/LaTeX templates as reference starting points only when the page marks them non-mandatory. Re-check language, anonymity, naming, file size, and support-material rules for the active event. |
| MCM/ICM | `https://www.comap.com/undergraduate/contests/mcm/` and `https://contest.comap.com/undergraduate/contests/mcm/` | Official contest instructions and summary-sheet resources | high | Use the active-year instructions and official summary-sheet resources. Do not transfer CUMCM/APMCM cover-page or Chinese section-order conventions. |

## Mandatory-Rule Hierarchy

Apply requirements in this order:

1. Active-year official contest rules and submission notice.
2. Active-year official problem package and required result templates.
3. Active-year official paper-format file or summary sheet.
4. Officially hosted reference template.
5. Repository writing and typesetting preferences.

When two layers conflict, the higher layer wins. Record the conflict in the project audit.

## Reusable Compliance Checks

Before drafting:

- identify the active contest, year, track, language, and problem ID;
- save the official rules, paper-format file, and required result templates without overwriting them;
- record whether the official template is mandatory or reference-only;
- identify anonymity, team/control-number, title-page, abstract-page, and support-material requirements;
- identify required output formats, file names, size/page limits, and submission deadline;
- identify whether code, AI-use disclosure, or additional artifacts must be submitted.

Before final submission:

- verify the paper against the active-year official source, not memory or a previous-year file;
- remove forbidden identifying information;
- verify title/abstract/numbering pages and page order;
- verify PDF readability, embedded figures, formulas, references, and file size;
- verify required result workbooks and support materials independently from the paper;
- archive the exact submitted files and the compliance audit.

## What May Be Reused

- the compliance-check sequence;
- the official-rule hierarchy;
- the distinction between mandatory rules and reference-only styling;
- the project audit record structure.

## What Must Not Be Generalized

- previous-year page limits, deadlines, file names, or file-size limits;
- CUMCM cover and numbering conventions to APMCM or MCM/ICM;
- APMCM reference-template typography as a mandatory rule;
- third-party LaTeX package behavior as an official contest guarantee;
- a locally convenient Word style as an organizer requirement.

## Repository Decision

Status: `accepted_reference_with_current_year_recheck_gate`

Reason:

- official contest formatting and submission rules materially affect eligibility;
- reusable value lies in the compliance workflow, not in freezing one year's template;
- binary Word/LaTeX template files should be added only after their source, license,
  active-year relevance, and rendering behavior are reviewed.
