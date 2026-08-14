# APMCM2026 B Style Imitation Regression Pitfall

| Field | Value |
|---|---|
| card_id | `APMCM2026_B_style_imitation_regression_pitfall` |
| source_material | modeling project: `04_projects/APMCM2026_B_Chip_Thermal_Optimization` |
| source_case | `04_projects/APMCM2026_B_Chip_Thermal_Optimization/09_audit/final_version_selection_and_knowledge_deposition_2026-08-11.md` |
| evidence_source | user feedback on 2026-08-11; final adopted PDF; rejected AI pseudocode rewrite |
| knowledge_type | pitfall |
| task_tags | `competition_writing; final_polish; algorithm_presentation; human_review` |
| model_tags | `pseudocode; step_algorithm; paper_structure; final_version_selection` |
| data_tags | `generated_pdf; final_pdf; audit_record` |
| domain_tags | `chip_thermal_management; general_competition_project` |
| recommended_views | `writing_view; validation_view` |
| pipeline_position | final paper polishing and release decision |
| input_type | an accepted or near-final paper plus a proposed style rewrite |
| output_type | accept/reject decision for the rewrite and a final-version record |
| applicable_conditions | late-stage paper polishing; local formatting change; user or reviewer can compare versions |
| unsuitable_conditions | early drafting where no coherent paper exists; official template requires the exact format; rewrite has been accepted by human review |
| reusable_parts | Treat whole-paper consistency and human acceptance as the final gate; record rejected AI rewrites as negative evidence. |
| non_reusable_parts | The exact APMCM2026 B PDF, chip-specific results, and the claim that Step-style pseudocode is always worse. |
| transferability | medium |
| risk_of_blind_imitation | high |
| recommended_combinations | `chinese-paper-writer`; `visualization-designer`; `model-validity-auditor`; `ai-disclosure-recorder` |
| reproduction_suggestions | Preserve before/after PDFs, render key pages, record user acceptance or rejection, and separate final adopted file from AI drafts. |

## 1. Core warning

At the final-paper stage, a local formatting change can make the paper look less coherent even when the changed page compiles successfully and the page itself is visually clean. “Looks more like an excellent paper” is not a sufficient adoption criterion.

## 2. Trigger conditions

- The paper already has a coherent whole-document rhythm.
- A late rewrite changes only the format of algorithms, figures, captions, or section headings.
- The rewrite is motivated by imitating another paper rather than by a concrete evidence gap.
- Human review says the result is worse.

## 3. Failure pattern

```text
reference paper has a visible style
-> AI imitates the local style
-> local page compiles and appears tidy
-> whole-paper rhythm becomes less natural
-> user rejects the rewrite
-> original PDF is restored as final
```

## 4. Reusable decision rule

Before accepting a final-stage style rewrite, check:

1. Does the change solve a real paper weakness, or only imitate another source?
2. Does it preserve the section's original argument rhythm?
3. Does it improve the reader's ability to understand the model and results?
4. Has the team accepted the full-page and neighboring-page effect?

If the answer is unclear, preserve the accepted original and mark the rewrite as a draft.

## 5. Non-reusable parts

Do not conclude that Step-style pseudocode is inherently bad. It may be suitable when an iterative algorithm, dynamic program, simulation, or search procedure is central and the paper needs a compact procedure statement. The pitfall is blind late-stage imitation without whole-paper acceptance.

## 6. Reproduction suggestions

Keep three artifacts:

- final adopted PDF;
- rejected rewrite PDF or source;
- short selection note explaining why the rewrite was rejected.

This makes the decision traceable and prevents future agents from reapplying the same rejected change.
