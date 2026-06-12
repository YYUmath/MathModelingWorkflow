# Misuse Warnings

This file records common misuse risks for optimization-modeling-expert.

## General warnings

1. Do not use a model only because it appeared in an excellent paper.
2. Do not use a complex model when a simpler baseline is more appropriate.
3. Do not ignore assumptions.
4. Do not report results without validation.
5. Do not overstate conclusions.
6. Do not treat correlation as causality.
7. Do not hide numerical or data problems.

## Update rule

Add warnings whenever a paper reveals a recurring misuse pattern.

## APMCM 2024 Chinese Optimization Warnings

Source basis: APMCM 2024 Chinese track official problem statements A and C. Evidence level is official problem statements only; keep these as reference-level warnings.

- Do not use a complex heuristic for a small binary decision set without first checking enumeration or an exact baseline.
- Do not present a proxy objective as the true physical or business objective. State what the proxy captures and what it cannot validate.
- Do not compare shape families, scenarios, or cooperation modes under different objective definitions or constraint checks.
- Do not treat a QUBO matrix as a complete model. The variable encoding, penalty terms, and decoded business decision are the core of the model.
- Do not report solver output without recomputing original feasibility, cost, capacity, timing, and exclusivity constraints.
- Do not claim cooperation is commercially better only because total cost decreases; note implementation complexity, fairness, and missing operational costs when applicable.
