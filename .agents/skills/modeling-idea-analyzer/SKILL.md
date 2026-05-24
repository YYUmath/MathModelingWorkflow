---
name: modeling-idea-analyzer
description: Analyze mathematical modeling ideas after task graph and domain analysis but before pipeline matching; identify the modeling essence, retrieve suitable modeling schemas, generate candidate routes, compare data needs, feasibility, interpretability, presentation value, and risks, and recommend main and backup ideas without forcing a fashionable model.
---

# Modeling Idea Analyzer

Use this skill after `task-graph-classifier` and, when needed, `domain-knowledge-analyst`, before `pipeline-pattern-matcher` and detailed modeling experts.

## Goal

Turn a task graph and domain understanding into several defensible modeling ideas.

This skill answers:

1. What is the modeling essence of the problem?
2. Which modeling schemas may fit?
3. Which routes are conservative, moderate, or high-risk?
4. What data, assumptions, implementation effort, explanation value, and failure risks does each route have?
5. Which models should not be used?

## Source Boundary

This skill is inspired by public mathematical-modeling and research-agent workflows such as LLM-MM-Agent, MathModelAgent, academic-research-skills, AutoResearchClaw, and Agent Laboratory.

Do not copy their prompts, code, or project-specific claims. Use them only as design references for schema retrieval, multi-agent handoff, claim-evidence review, verification gates, and plan-experiment-report flow.

Official competition materials remain the strongest training evidence in this repository.

## Core Workflow

1. Read the task graph and domain analysis.
2. Identify the modeling essence and decision object.
3. Classify each subproblem with non-exclusive task types.
4. Retrieve possible modeling schemas from `references/modeling_schema_library.md`.
5. Generate at least three idea routes:
   - conservative and stable,
   - moderate innovation,
   - high-risk high-reward.
6. Compare routes using `templates/route_comparison_table.md`.
7. Apply verification gates from `references/route_comparison_rules.md`.
8. Mark unsuitable models and blind-imitation risks.
9. Recommend main route, backup route, and routes to abandon.

## Required Output

### 1. Modeling Essence

Summarize the problem in one or two sentences as a mathematical decision, prediction, evaluation, mechanism, simulation, network, or classification problem.

### 2. Candidate Modeling Ideas

Use the report structure in `templates/modeling_idea_report_template.md`.

### 3. Route Comparison

Use `templates/route_comparison_table.md`.

### 4. Verification Gate

For each route, state:

- minimum feasible experiment,
- required data,
- expected output,
- claim-evidence check,
- reason to keep, revise, or abandon.

### 5. Skill Routing

Recommend the next skills, such as:

- `pipeline-pattern-matcher`
- `model-interface-auditor`
- `model-feasibility-tester`
- one or more modeling expert skills
- `code-reproduction-orchestrator`

## Rules

- Do not choose a model only because it looks advanced.
- Do not stack models without data, result, and conclusion interfaces.
- Do not present assumptions as facts.
- Do not ignore official problem deliverables.
- Always include models that should not be used and why.
- Prefer simple routes when data is weak or time is limited.
- A route cannot be recommended unless it has a plausible feasibility test.
