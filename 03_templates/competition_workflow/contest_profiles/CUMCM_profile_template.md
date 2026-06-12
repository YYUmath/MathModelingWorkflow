# CUMCM Contest Profile Template

## 1. Profile Metadata

- Profile ID: `CUMCM`
- Contest:
- Year:
- Problem:
- Active workflow mode:
- Project path:
- Created:
- Last updated:

## 2. Contest Orientation

| Dimension | Requirement |
|---|---|
| Primary language | Chinese |
| Main paper style | Chinese mathematical modeling competition paper |
| Output focus | Problem fit, model chain, reproducible results, clear figures/tables |
| Common deliverables | Paper, result workbooks or attachments when required, code, figures, tables, AI disclosure when required |
| Main risk | Model stacking, unsupported claims, unverified result files, decorative algorithms |

## 3. Source and Compliance Boundary

| Source type | Allowed? | Notes |
|---|---|---|
| Official problem statement | yes | Prefer official contest or organizer pages. |
| Official attachments and templates | yes | Preserve raw files; do not overwrite. |
| Official excellent papers | yes for training | Treat author choices separately from official guidance. |
| Official post-contest guidance | yes for training | Store separately from paper analysis. |
| Unofficial solutions, blogs, CSDN, forums, GitHub answers | no for official training evidence | Do not treat as official guidance. |
| Current-year live contest discussions | no during live competition | Follow live competition compliance rules. |

## 4. Default Skill Emphasis

| Stage | Primary Skills |
|---|---|
| Problem understanding | `problem-understanding-researcher`, then `task-graph-classifier` and `domain-knowledge-analyst` |
| Professional-domain baseline | `professional-domain-modeling-expert` when mechanisms, standards, or industry constraints materially affect route choice |
| Modeling ideas | `modeling-idea-analyzer`, then modeling expert Skills |
| Full route design | `pipeline-pattern-matcher` |
| Interface audit | `model-interface-auditor` |
| Feasibility and code | `model-feasibility-tester`, `code-reproduction-orchestrator` |
| Figures and paper | `visualization-designer`, `chinese-paper-writer` |
| Format compliance | `03_templates/competition_paper/official_format_compliance_checklist.md` using the active-year official format file |
| Final paper flowchart | `paper-flowchart` after the main paper is mostly complete |
| Final audit | `model-validity-auditor`, `ai-disclosure-recorder` when required |

## 5. CUMCM-specific Output Gates

| Gate | Required check |
|---|---|
| Official requirement fit | Each subproblem answers the original statement, not only the paper's restatement. |
| Result artifact fit | Required xlsx/csv/txt templates are identified and filled or explicitly unavailable. |
| Model interface fit | Outputs from earlier subproblems feed later decisions or conclusions. |
| Code reproducibility | Project code has a clear entrypoint and output manifest. |
| Chinese paper fit | Abstract is written after the main body and traces core results. |
| Official format fit | The active-year official format file and `official_format_compliance_checklist.md` have been checked; previous-year rules are not assumed. |
| Final flowchart fit | The final draw.io flowchart is synchronized from the near-final paper, uses the paper's terminology, and maps every node to real evidence or conclusions. |
| Evidence confidence | OCR, missing result files, missing code, or unofficial sources reduce confidence. |

## 6. Not to Generalize

- Do not treat one excellent paper's algorithm as a contest rule.
- Do not promote OCR appendix code into reusable scripts.
- Do not use unverified numerical tables as benchmarks.
- Do not copy paper wording or structure verbatim.
