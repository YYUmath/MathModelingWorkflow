---
name: knowledge-card-builder
description: Extract reusable subproblem-level knowledge cards from an official-source mathematical modeling training sample, official excellent paper, official guidance note, modeling project, or case study, including transferability, blind-imitation risk, recommended views, and evidence source.
---

# Knowledge Card Builder

Use this skill after a full-problem Case Study has been created.

## Goal

Convert reusable experience into small, tagged Knowledge Cards.

Each card should capture one reusable unit of experience.

For writing knowledge, capture reusable rhetorical decisions rather than
source-paper wording. Use `templates/writing_strategy_card_template.md` and
`references/writing_strategy_card_maturity.md`.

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

Writing strategy cards must additionally include:

22. strategy_level
23. rhetorical_job
24. reusable_move_sequence
25. required_input_evidence
26. source_cases
27. evidence_count
28. maturity
29. pressure_test_status
30. validation_record
31. positive_language_evidence_count
32. source_eligibility_audit_status

## Rules

- Do not create one large card for the whole paper.
- Do not copy original paper or official guidance text.
- Do not treat paper-specific indicators, parameters, outputs, or conclusions as directly reusable.
- Each card must state what can be transferred and what cannot be transferred.
- Each card must include evidence_source.
- Each card must include recommended_views.
- If evidence is weak, mark transferability lower.
- If a method can easily be misused, mark risk_of_blind_imitation clearly.
- Do not store original sentences, decorative phrase lists, or instructions to
  imitate exact wording as writing strategies.
- A writing strategy observed in one paper must normally remain `candidate`.
- Do not mark a writing strategy `stable_reference` unless it has repeated
  cross-case evidence, passed a cross-type or relevant same-type pressure
  test, and received human approval.
- Do not count project or practice papers as positive excellent-paper language
  evidence. They may support negative cases, evidence-chain checks, and
  pressure tests.
- Do not count an official excellent-paper passage as positive language
  evidence until passage-level source eligibility has passed.

## Supporting files

- `references/writing_strategy_card_maturity.md`
- `templates/writing_strategy_card_template.md`
- `checklists/writing_strategy_card_checklist.md`

## Output location

Save cards under:

02_knowledge_base/02_knowledge_cards/

Choose the subfolder according to the card type.
