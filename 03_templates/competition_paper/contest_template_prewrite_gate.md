# Contest Template Prewrite Gate

Use this gate before drafting the first paper section.

## Purpose

The paper must be drafted inside the active contest's required or reference template logic
from the beginning. Do not write a generic paper first and try to retrofit the contest
format at the end.

## Required Inputs

| Input | Required check |
|---|---|
| Contest profile | CUMCM, APMCM, MCM/ICM, or another active profile is selected. |
| Official source | Active-year rules, problem package, paper-format file, summary sheet, or hosted template are recorded. |
| Template authority | Each template is marked `mandatory`, `reference-only`, or `unclear`. |
| Writing language | Required language and section expectations are known. |
| Identity/anonymity rules | Team/control-number, title page, summary/abstract page, and identifying-information rules are known. |
| Artifact rules | Required result files, support materials, code, and AI disclosure requirements are known. |

## Drafting Decision

| Template status | Action |
|---|---|
| Mandatory official template available | Draft directly inside that template's section order and required pages. |
| Official reference-only template available | Use it as the starting layout unless it conflicts with mandatory rules. |
| Official rules available but no template | Draft using the repository paper outline adapted to the official section/page requirements. |
| Template status unclear | Stop paper drafting and complete `official_format_compliance_checklist.md` source review first. |

## Contest-Specific Drafting Notes

### CUMCM

- Follow the active-year official paper-format file.
- Use Chinese mathematical modeling paper structure unless the problem statement specifies otherwise.
- Preserve required cover, numbering, abstract, result-template, and anonymity rules from the official source.

### APMCM

- Follow the active-year APMCM notice, problem package, and submission instructions.
- Use officially hosted Word/LaTeX templates only according to their stated authority.
- Do not treat a reference-only template or third-party LaTeX implementation as mandatory.

### MCM/ICM

- Follow active-year COMAP instructions and summary-sheet requirements.
- Draft in English report style; do not import Chinese contest cover-page or section-order habits.

## Output

Create or update a project note:

```text
04_projects/<project_name>/08_paper/template_selection_note.md
```

For non-project or global tests, save under:

```text
06_outputs/papers/template_selection_note.md
```

The note should record:

- selected contest profile;
- official source URLs or local source files;
- template status;
- chosen paper skeleton;
- rules that affect writing from the first draft;
- unresolved format risks.
