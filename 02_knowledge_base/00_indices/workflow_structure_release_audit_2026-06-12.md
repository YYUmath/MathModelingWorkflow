# Workflow Structure Release Audit

- Audit date: 2026-06-12
- Scope: repository workflow structure, Skill routing, stage handoffs, output paths, and GitHub publication boundary
- Release decision: structurally ready after the fixes recorded below; generated caches and intermediate artifacts must remain outside Git

## 1. Overall Structure Judgment

The repository has two correctly separated operating chains:

1. Official-source training: verified source -> full-problem case study -> knowledge cards -> candidate pipeline patterns -> reproduction or guidance comparison -> indices and task views -> conservative Skill evolution.
2. Actual competition: problem understanding -> task graph -> domain analysis -> professional-domain baseline when needed -> modeling ideas -> route comparison -> subproblem models -> interface audit -> feasibility test -> final route -> reproducible code/results -> visual evidence -> paper writing -> final paper flowchart -> official format audit -> final validity audit.

The GitHub collaboration layer is also correctly separated from modeling judgment:

```text
github-collaboration-orchestrator
-> git-publish-orchestrator
-> explicit publication boundary, verification, commit, and push
```

GitHub or CI success does not replace model validity, evidence traceability, or reproducibility review.

## 2. Stage Interface Audit

| Previous stage | Output | Next stage | Required use | Judgment |
|---|---|---|---|---|
| Stage 1 problem understanding | question targets, inputs, outputs, hidden constraints, success criteria | Stage 2 task graph | decomposes requirements without selecting models early | connected |
| Stage 2 task graph | dependencies and task tags | Stage 3 and Stage 3.5 | identifies where domain mechanisms affect the route | connected |
| Stage 3 domain analysis | variables, mechanisms, constraints | Stage 3.5 professional-domain baseline | converts domain facts into formula and constraint directions | connected when applicable |
| Stage 3.5 professional-domain baseline | domain-grounded modeling directions | Stage 4 modeling ideas | prevents generic model-first route selection | connected |
| Stage 4 modeling ideas | candidate schemas and feasibility tests | Stage 5 route design | supports horizontal comparison and route selection | connected |
| Stage 5 route design | whole-problem candidate chains | Stage 6 detailed models and Stage 7 interface audit | supplies model roles and handoff expectations | connected |
| Stage 6 detailed models | formulas, algorithms, inputs, outputs | Stage 7 and Stage 8 | enables logical handoff and minimum experiments | connected |
| Stage 7 interface audit | data/result/conclusion handoff findings | Stage 8 feasibility and Stage 9 selection | rejects disconnected model stacking | connected |
| Stage 8 feasibility | runnable evidence, numerical and runtime findings | Stage 9 final route | supports evidence-based route commitment | connected |
| Stage 9 final route | main, backup, and abandoned routes | Stage 10 formal implementation | controls code scope and rollback options | connected |
| Stage 10 formal results | run commands, artifacts, result traceability | Stage 11, Stage 12, and Stage 13 | supplies figure/table data and paper evidence | connected |
| Stage 11 and 11.5 visual evidence | conclusion-supporting figures/tables and audit | Stage 12 paper | prevents decorative or unsupported visuals | connected |
| Stage 12 paper | accepted question packets and near-final manuscript | Stage 12.5 final flowchart | makes the flowchart a manuscript synopsis rather than an early route diagram | connected |
| Stage 12.5 final flowchart | synchronized editable draw.io source and audit | Stage 12.8 and Stage 13 | preserves the actual model-result-conclusion chain | connected |
| Stage 12.8 format audit | official submission compliance record | Stage 13 final audit | prevents valid modeling work from failing submission rules | connected |
| Stage 13 final audit | final validity and reproducibility judgment | release | final release gate | connected |

## 3. Integration Checks

| Check | Result |
|---|---|
| Every project Skill directory has a `SKILL.md` | pass |
| Skill frontmatter names match directory names | pass for project Skills |
| Backtick support-file references in project `SKILL.md` files exist | pass |
| Markdown relative links in `.agents`, `02_knowledge_base`, `03_templates`, and `docs` resolve | pass |
| Legacy single-paper and exclusive problem-type directory conflicts | none found |
| Case-study, knowledge-card, and pipeline indices parse as CSV | pass: 9 case studies, 76 cards, 11 pipelines |
| Python source syntax without writing bytecode caches | pass: 26 files parsed |
| `paper-flowchart` template XML, text, and layout audit | pass: 8 of 8 templates, 0 findings |
| Project-first output routing | pass after aligning the legacy flowchart policy |

## 4. Fixes Applied Before Release

1. Aligned the legacy `AGENTS.md` flowchart policy with Stage 12.5 and the `paper-flowchart` Skill:
   - project-first paths are authoritative;
   - root `paper/figures/` is only a global or non-project fallback;
   - the paper's actual topology is authoritative;
   - generic linear routes, fixed question containers, and arbitrary node-count targets are not mandatory.
2. Completed live-competition routing documents:
   - named `problem-understanding-researcher` as the first Skill;
   - inserted `professional-domain-modeling-expert` before modeling ideas when applicable;
   - made official format compliance explicit before final validity audit.
3. Restored the Git exclusion boundary for raw caches, generated outputs, secrets, temporary files, previews, and rebuildable candidate tables.
4. Repaired five `paper-flowchart` templates whose default connectors crossed edges or passed through nodes.
5. Added the root `README.md` and `requirements.txt` so a GitHub reader can understand the workflow and install the core runtime dependencies.

## 5. Publication Boundary

Include in Git:

- `.agents/skills/` project Skills and their support files;
- `02_knowledge_base/` durable case studies, cards, pipelines, indices, guidance notes, and presentation knowledge;
- `03_templates/` reusable workflow and paper templates;
- reproducible project code, compact final evidence, final paper artifacts, and audit records under `04_projects/`;
- reusable helper scripts under `05_scripts/`;
- durable external Skill snapshots and integration evidence under `99_external/`;
- routing specifications and deliberate implementation plans under `docs/`;
- root flowchart export utility code when used as a global fallback.

Exclude from Git:

- `00_raw_papers/` local source cache;
- root `06_outputs/` generated and test outputs;
- Python caches, LaTeX intermediates, office lock files, preview pages, OCR page caches, secrets, archives, and rebuildable scenario-candidate tables.

## 6. Residual Boundaries

1. The mock urban-flood project demonstrates Stage 1 through Stage 13 reasoning and reproducible artifacts, but it does not independently prove every future contest's Stage 12.5 or Stage 12.8 acceptance.
2. Official-source local cache paths remain useful traceability notes even though the cache itself is excluded from Git.
3. A successful repository release does not promote candidate or validated-reference pipelines to stable pipelines.
4. The current shell environment can run the mock urban-flood workflow and WZU question-one solver, but it lacks `scipy` and `scikit-learn`; the four root reproduction scripts therefore require installation from `requirements.txt` before a fresh rerun.
