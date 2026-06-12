---
name: task-graph-classifier
description: Decompose a mathematical modeling problem into a subproblem task graph, identify task tags for each subproblem, analyze dependencies, and recommend follow-up modeling skills.
---

# Task Graph Classifier

Use this skill when the user provides a new mathematical modeling problem or asks how to start modeling.

## Goal

Build a task graph instead of forcing the whole problem into one category.

For live competitions, the task graph should expose modeling leverage: which subproblem defines the key decision, which subproblem supplies parameters or scenarios, which subproblem can carry the main innovation, and which parts should stay as reliable baseline work.

Use the preliminary question directions from `problem-understanding-researcher` as hypotheses. Verify, refine, split, or merge them instead of copying them mechanically.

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

Compare this table against the Stage 1 preliminary directions and explain any changes.

### 2. Whole-problem structure

Explain whether the problem is a multi-stage problem and identify the likely modeling pipeline.

State:

- the final decision or conclusion the paper must support,
- the strongest candidate subproblem for modeling innovation,
- subproblems that should probably use stable baseline methods,
- where earlier outputs should influence later questions.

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
- Do not make the graph only a numbered restatement of the problem. It must reveal dependencies, modeling leverage, and possible route choices.
- Do not accept Stage 1 direction labels blindly; revise them when the input/output, deliverable, or dependency structure shows a different modeling task.
