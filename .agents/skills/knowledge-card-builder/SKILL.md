---
name: knowledge-card-builder
description: Extract reusable subproblem-level knowledge cards from an excellent mathematical modeling paper or an existing case study, including model modules, data processing, visualization, validation, writing patterns, interfaces, and pitfalls.
---

# Knowledge Card Builder

Use this skill after a full-problem case study has been created.

## Goal

Convert reusable experience into small, tagged knowledge cards.

Each card should capture one reusable unit of experience. A card must not summarize the whole paper.

## Knowledge card types

Use one of the following types:

- problem_decomposition
- model_module
- model_interface
- data_processing
- visualization_pattern
- validation_pattern
- writing_pattern
- pitfall

## Required fields

Each knowledge card must include:

1. card_id
2. source_paper
3. source_case
4. knowledge_type
5. task_tags
6. model_tags
7. data_tags
8. domain_tags
9. pipeline_position
10. input_type
11. output_type
12. applicable_conditions
13. unsuitable_conditions
14. reusable_parts
15. non_reusable_parts
16. recommended_combinations
17. risk_of_blind_imitation
18. reproduction_suggestions

## Rules

- Do not create one large card for the whole paper.
- Do not copy original paper text.
- Do not treat paper-specific indicators, parameters, or conclusions as directly reusable.
- Each card must state what can be transferred and what cannot be transferred.
- If a card is only useful in a narrow domain, mark its transferability as low or medium.
- If a method can easily be misused, mark blind-imitation risk clearly.

## Output location

Save cards under:

`02_knowledge_base/02_knowledge_cards/`

Choose the subfolder according to the card type.
