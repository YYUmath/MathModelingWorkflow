# Live Competition Mode

## 1. Purpose

Use this mode during an active modeling competition. It prioritizes originality, compliance, traceability, and time-risk control.

## 2. Compliance Boundary

Do not search, browse, summarize, cite, or reuse current-year problem discussions, answers, repositories, blogs, forums, social media, or chat group content.

Allowed sources depend on contest rules and may include authoritative background materials, textbooks, official data, institutional reports, and academic papers. Record all sources used.

## 3. Skill Route

```text
problem-understanding-researcher
-> task-graph-classifier
-> domain-knowledge-analyst when domain mechanisms matter
-> professional-domain-modeling-expert when professional mechanisms, standards, or industry constraints materially affect route choice
-> modeling-idea-analyzer
-> pipeline-pattern-matcher
-> modeling expert Skills
-> model-interface-auditor
-> model-feasibility-tester
-> code-reproduction-orchestrator
-> visualization-designer
-> contest template prewrite gate
-> question-level writing review packets
-> chinese-paper-writer or research-paper-writing depending on contest profile
-> paper-flowchart after the main paper is mostly complete
-> official format compliance audit using the active contest profile
-> model-validity-auditor
-> ai-disclosure-recorder when required
```

## 4. Required Project Outputs

Use project-first paths:

```text
04_projects/<project_name>/06_figures/
04_projects/<project_name>/07_tables/
04_projects/<project_name>/08_paper/
04_projects/<project_name>/09_audit/
04_projects/<project_name>/10_ai_usage/
```

For CUMCM-style papers, the near-final paper stage should also produce:

```text
04_projects/<project_name>/08_paper/figures/final-flow-outline.md
04_projects/<project_name>/08_paper/figures/final-flow.drawio
04_projects/<project_name>/09_audit/final_flowchart_audit.md
```

Do not treat the early technical route diagram as the final paper flowchart. The final flowchart must be synchronized from the near-final paper.

## 5. Time-risk Gate

| Risk | Check |
|---|---|
| Model over-complexity | Is there a simpler backup route? |
| Data missing | Are assumptions explicit and defensible? |
| Code runtime | Can all final outputs be regenerated in time? |
| Template before writing | Has `03_templates/competition_paper/contest_template_prewrite_gate.md` selected the active contest template before drafting? |
| Question-level writing review | Has each question's restatement, analysis, assumptions/symbols, model/solution, and results/analysis been accepted before insertion into the full draft? |
| Question evidence package | Does each question include analysis process, necessary figures, result/audit tables, written interpretation, and a claim-evidence map? |
| Paper traceability | Does each conclusion cite formulas, data, figures, tables, code outputs, or references? |
| Flowchart synchronization | Does every final-flowchart node map to the near-final paper and its evidence chain? |
| Official format compliance | Has the active-year official format file been checked with `03_templates/competition_paper/official_format_compliance_checklist.md`? |
| AI disclosure | Is assistance recorded if required? |
