---
name: ai-disclosure-recorder
description: Record AI tool usage during mathematical modeling, including tool name, date, purpose, prompt summary, output summary, adoption status, human modifications, and effect on conclusions.
---

# AI Disclosure Recorder

Use this skill whenever AI assistance affects modeling, coding, writing, visualization, translation, debugging, or review.

## Required record

1. Tool name and version.
2. Date.
3. Modeling stage.
4. User prompt summary.
5. AI output summary.
6. Whether the output was adopted.
7. Human modifications.
8. Whether it affected core modeling conclusions.

## Output location

Save records to:

- `04_projects/<project_name>/10_ai_usage/AI工具使用详情.md` when the work belongs to a project.
- `06_outputs/ai_usage/AI工具使用详情.md` only for global outputs, template tests, cross-project summaries, or non-project tasks.

## Rules

- Do not fabricate usage records.
- Record only actual AI assistance.
- Distinguish AI output from human modifications.
- Record whether the AI output affected core conclusions.
