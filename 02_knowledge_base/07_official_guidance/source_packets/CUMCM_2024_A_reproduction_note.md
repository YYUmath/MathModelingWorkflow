# CUMCM 2024 A Reproduction Note

## Available Reproduction Inputs

| Input | Local path | Status |
|---|---|---|
| Official problem statement | `00_raw_papers/CUMCM_2024_A/CUMCM_2024_A_problem_statement.txt` | readable |
| Official result templates | `00_raw_papers/CUMCM_2024_A/problem_attachment_cn/A题/附件/` | readable |
| A163 paper OCR | `00_raw_papers/CUMCM_2024_A/A163_official_paper_ocr.txt` | readable with formula/code noise |
| Official guidance OCR | `00_raw_papers/CUMCM_2024_A/official_guidance_ocr.txt` | readable with formula noise |
| Paper submitted result files | not found | unavailable |
| Paper original code files | not found as downloadable files | appendix images only |

## Reproduction Decision

Do not mark A163 as reproduced yet.

Reasons:

1. The official page displays the paper as images.
2. The paper appendix lists code and result files, but separate files are not available locally.
3. OCR code contains symbol/operator corruption and should not be executed as source.
4. Paper body tables cannot be checked against submitted `result*.xlsx` files.

## Recommended Future Reproduction Plan

1. Implement a clean Python module from the verified model logic, not from OCR code.
2. Use official templates as output contracts for Q1, Q2, and Q4.
3. Add unit tests for:
   - spiral arc-length inversion,
   - follower-handle distance constraint,
   - velocity propagation,
   - rectangle collision,
   - path segment boundary continuity.
4. Compare reproduced headline values against A163 and official guidance:
   - Q2 terminal time near 412.473894 s,
   - Q3 minimum pitch near 0.450338 m,
   - Q5 leading speed near 1.246266 m/s.
5. Record any mismatch before using the reproduced code as training evidence.
