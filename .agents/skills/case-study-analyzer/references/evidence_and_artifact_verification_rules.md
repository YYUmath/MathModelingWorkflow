# Evidence and Artifact Verification Rules

Use this reference when evaluating the reliability of a Case Study.

## 1. Input completeness

Before analysis, check:

1. Official problem statement readability.
2. Excellent paper text extraction.
3. Whether the paper is text-based or scanned.
4. Attachment availability.
5. Official output templates.
6. Paper result files.
7. Code or supplementary materials.
8. Whether body tables can be verified against result files.

## 2. Scanned paper handling

If a paper is scanned:

1. Record the reading method.
2. Record verifiable page range.
3. Record unverified content.
4. Reduce confidence when key sections cannot be verified.

Do not claim complete evidence coverage when OCR or text extraction is partial.

## 3. Required result artifact verification

If the official problem requires submitted files such as xlsx, csv, txt, or other structured outputs, distinguish:

1. Official template exists.
2. Paper actual result file exists.
3. Paper body tables match result files.
4. Unable to verify.

## 4. Evidence confidence levels

Use:

- high: directly verified from official problem, paper text, readable artifact, or result file.
- medium: inferred from readable paper content but not independently verified.
- low: based on partial extraction, scanned pages, missing result files, or unsupported paper claims.
- unknown: cannot be verified from available inputs.

## 5. Confidence reduction triggers

Reduce confidence when:

1. Official problem statement is missing.
2. Paper is scanned and only partially readable.
3. Required result files are missing.
4. Attachments are missing.
5. Paper body tables cannot be checked against submitted artifacts.
6. Important formulas, data, or figures cannot be extracted.
7. The paper makes claims without reproducible evidence.

## 6. Required tables

Artifact verification table:

| Required artifact | Official template exists? | Paper result file exists? | Body-result consistency verified? | Evidence | Confidence impact |
|---|---|---|---|---|---|

Evidence confidence table:

| Claim or section | Evidence source | Verification status | Confidence | Limitation |
|---|---|---|---|---|
