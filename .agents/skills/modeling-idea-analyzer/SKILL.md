---
name: modeling-idea-analyzer
description: Analyze mathematical modeling ideas after task graph and domain analysis but before pipeline matching; identify the modeling essence, retrieve suitable modeling schemas, generate candidate routes, compare data needs, feasibility, interpretability, presentation value, and risks, and recommend main and backup ideas without forcing a fashionable model.
---

# Modeling Idea Analyzer

Use this skill after `task-graph-classifier`, `domain-knowledge-analyst`, and, when applicable, `professional-domain-modeling-expert`, before `pipeline-pattern-matcher` and detailed modeling experts.

## Goal

Turn a task graph and domain understanding into several defensible modeling ideas.

At this stage, produce a concise and revisable route hypothesis. Do not turn
early route analysis into a premature final model, detailed solver commitment,
or paper-ready derivation. Detailed choices are made question by question after
candidate comparison and runnable validation.

This skill answers:

1. What is the modeling essence of the problem?
2. Which modeling schemas may fit?
3. Which routes are conservative, moderate, or high-risk?
4. What data, assumptions, implementation effort, explanation value, and failure risks does each route have?
5. Why is each model suitable, what is its advantage over plausible alternatives, and how does it support adjacent subproblems?
6. Which models should not be used?

## Source Boundary

This skill is inspired by public mathematical-modeling and research-agent workflows such as LLM-MM-Agent, MathModelAgent, academic-research-skills, AutoResearchClaw, and Agent Laboratory.

Do not copy their prompts, code, or project-specific claims. Use them only as design references for schema retrieval, multi-agent handoff, claim-evidence review, verification gates, and plan-experiment-report flow.

Official competition materials remain the strongest training evidence in this repository.

## Core Workflow

1. Read the task graph, domain analysis, and professional-domain modeling baseline when available.
2. Identify the modeling essence and decision object.
3. Classify each subproblem with non-exclusive task types.
4. Retrieve possible modeling schemas from `references/modeling_schema_library.md`.
5. For each question or subproblem, list candidate model families or tactical choices with only the core relation or algorithm logic needed to distinguish them, plus concrete function, usable inputs, expected outputs, advantages, risks, and rejection reasons.
6. Generate at least three idea routes:
   - conservative and stable,
   - moderate innovation,
   - high-risk high-reward.
7. Compare routes using `templates/route_comparison_table.md`.
8. Apply verification gates from `references/route_comparison_rules.md`.
9. Mark unsuitable models and blind-imitation risks.
10. Recommend a provisional main direction, backup direction, routes to abandon, and the question-level tests that will finalize the details.

## Required Output

### 1. Modeling Essence

Summarize the problem in one or two sentences as a mathematical decision, prediction, evaluation, mechanism, simulation, network, or classification problem.

### 2. Candidate Modeling Ideas

Use the report structure in `templates/modeling_idea_report_template.md`.

### 3. Question-Level Model Options

For each question or subproblem, provide:

| Question | Candidate model | Core formula or algorithm | Function in solution | Inputs | Outputs | Advantage | Main risk | Decision |
|---|---|---|---|---|---|---|---|---|

The formula or algorithm column may use objective functions, constraints, recurrence relations, scoring formulas, similarity measures, simulation logic, graph algorithms, or pseudocode when needed to distinguish candidates. Omit premature detail that cannot yet be justified.

### 4. Route Comparison

Use `templates/route_comparison_table.md`.

### 5. Technical Route Sketch

Before handing off to `pipeline-pattern-matcher`, provide an ordered sketch
showing each question, candidate model family or unresolved tactical choice,
input, output, downstream use, expected evidence, and minimum verification
gate. Mark untested choices as provisional rather than selected.

### 6. Verification Gate

For each route, state:

- minimum feasible experiment,
- required data,
- expected output,
- claim-evidence check,
- reason to keep, revise, branch, or abandon.

### 7. Skill Routing

Recommend the next skills, such as:

- `pipeline-pattern-matcher`
- `model-interface-auditor`
- `model-feasibility-tester`
- one or more modeling expert skills
- `code-reproduction-orchestrator`

## Rules

- Do not choose a model only because it looks advanced.
- Do not override a professional-domain modeling baseline without explaining why.
- Do not choose the most stable route automatically if a moderate innovation route has clear problem-fit or paper-value advantages.
- Do not stack models without clear parameter transfer, result use, and conclusion support.
- Do not present assumptions as facts.
- Do not ignore official problem deliverables.
- Always include models that should not be used and why.
- Prefer simple routes when data is weak or time is limited, but do not let convenience erase useful modeling ambition.
- Do not output only route names; give enough technical detail for pipeline design, feasibility testing, and expert modeling.
- A route cannot be recommended unless it has a plausible feasibility test.
- Do not call an early route or question model final, accepted, optimal, or current-best before question-level comparison and validation.
- Keep the route hypothesis compact enough to revise when an upstream question produces unexpected evidence.
