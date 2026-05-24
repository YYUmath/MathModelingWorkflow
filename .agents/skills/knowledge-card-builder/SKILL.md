---
name: knowledge-card-builder
description: Extract reusable subproblem-level knowledge cards from an official-source mathematical modeling training sample, official excellent paper, official guidance note, modeling project, or case study, including transferability, blind-imitation risk, recommended views, and evidence source.
---

# Knowledge Card Builder

Use this skill after a full-problem Case Study has been created.

## Goal

Convert reusable experience into small, tagged Knowledge Cards.

Each card should capture one reusable unit of experience.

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

Each Knowledge Card must include:

1. card_id
2. source_material
3. source_case
4. evidence_source
5. knowledge_type
6. task_tags
7. model_tags
8. data_tags
9. domain_tags
10. recommended_views
11. pipeline_position
12. input_type
13. output_type
14. applicable_conditions
15. unsuitable_conditions
16. reusable_parts
17. non_reusable_parts
18. transferability
19. risk_of_blind_imitation
20. recommended_combinations
21. reproduction_suggestions

## Rules

- Do not create one large card for the whole paper.
- Do not copy original paper or official guidance text.
- Do not treat paper-specific indicators, parameters, outputs, or conclusions as directly reusable.
- Each card must state what can be transferred and what cannot be transferred.
- Each card must include evidence_source.
- Each card must include recommended_views.
- If evidence is weak, mark transferability lower.
- If a method can easily be misused, mark risk_of_blind_imitation clearly.

## Output location

Save cards under:

02_knowledge_base/02_knowledge_cards/

Choose the subfolder according to the card type.
