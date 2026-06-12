---
name: domain-knowledge-analyst
description: Analyze the domain background, real-world mechanisms, variables, constraints, and modeling implications of a mathematical modeling problem before selecting models.
---

# Domain Knowledge Analyst

Use this skill when a modeling problem depends on real-world background, domain mechanisms, policy constraints, engineering constraints, or specialized terminology.

## Goal

Understand the real-world problem before choosing mathematical models.

This skill explains domain background and constraints. When domain knowledge should shape formulas, mechanisms, or professional modeling directions, hand off to `professional-domain-modeling-expert` before route selection.

## Required output

1. Domain background.
2. Real-world essence of the problem.
3. Modeling objects.
4. Decision objectives.
5. Key variables and their meanings.
6. Possible units of variables.
7. Domain constraints.
8. Mechanism relationships.
9. Modeling implications.
10. Whether `professional-domain-modeling-expert` should set a domain modeling baseline.
11. Knowledge gaps that require verification.

## Variable table

Use this format when possible:

| Variable or indicator | Real-world meaning | Possible unit | Role in modeling | Notes |
|---|---|---|---|---|

## Mechanism table

Use this format when possible:

| Relationship | Explanation | Possible model | Risk |
|---|---|---|---|

## Rules

- Do not invent domain facts.
- Mark unverifiable domain claims as assumptions or items to verify.
- Do not choose a model only because it is common.
- Explain how domain analysis affects model selection.
- Do not turn domain facts directly into a full route when the professional mechanism needs formula or constraint interpretation first; route to `professional-domain-modeling-expert`.
