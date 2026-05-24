---
name: task-graph-classifier
description: Decompose a mathematical modeling problem into a subproblem task graph, identify task tags for each subproblem, analyze dependencies, and recommend follow-up modeling skills.
---

# Task Graph Classifier

Use this skill when the user provides a new mathematical modeling problem or asks how to start modeling.

## Goal

Build a task graph instead of forcing the whole problem into one category.

## Task tags

Use task tags such as:

- evaluation
- prediction
- optimization
- mechanism
- simulation
- graph_network
- classification
- clustering
- sensitivity_analysis
- robustness_analysis
- data_processing
- visualization
- writing

## Required output

### 1. Subproblem task graph

| Subproblem | Goal | Primary task tags | Secondary task tags | Dependencies | Later use |
|---|---|---|---|---|---|

### 2. Whole-problem structure

Explain whether the problem is a multi-stage problem and identify the likely modeling pipeline.

### 3. Knowledge retrieval plan

For each subproblem, state which knowledge cards, case studies, pipeline patterns, or domain notes should be searched.

### 4. Skill routing

Recommend which skills should be used next. For a full modeling workflow, route to `modeling-idea-analyzer` after task decomposition and domain analysis, before `pipeline-pattern-matcher`.

## Rules

- Do not classify the entire problem into one exclusive type.
- A subproblem may have multiple tags.
- State assumptions clearly.
- Do not choose a model before understanding the problem objective, input, output, and constraints.
- Do not rely on official-source or excellent-paper experience before analyzing the current problem.
- Do not skip modeling-idea analysis when the user needs route design, model selection, or competition strategy.
