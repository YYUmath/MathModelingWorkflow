# Abstract Competition Style Checklist

Use this checklist before finalizing a Chinese mathematical modeling abstract.

## Whole-Paper Distillation

- [ ] The abstract reflects the final paper, not an early solution plan.
- [ ] The abstract uses the default competition surface: overall opening + one evidence-weighted paragraph for each top-level question + optional final validation/conclusion paragraph, unless the official template requires another form.
- [ ] Paragraph count follows top-level questions; subquestions, branches, and scenarios remain inside their corresponding top-level question paragraph.
- [ ] Each question paragraph states its target, model or method, solution process, and principal result.
- [ ] Each question paragraph has visible logical progression, but connector count and identical sentence rhythm are not treated as quality targets.
- [ ] If the active profile is `team-progressive`, each question paragraph begins with its target, basis, inherited result, or mathematical object rather than a bare conclusion or headline number.
- [ ] If the active profile is `team-progressive`, `首先—其次—再次/在此基础上—最后` (or the recorded project sequence) appears only where the paragraph contains those distinct reasoning jobs; this team preference is not described as an official scoring rule.
- [ ] Each substantial question paragraph explains its modeling basis, model construction, solution logic, and result interpretation; it is not reduced to `model name + result`.
- [ ] A question-level content packet was completed before drafting each substantive question paragraph.
- [ ] Transition words expose real reasoning steps rather than connecting a flat algorithm list.
- [ ] Every named algorithm is followed by the action it performs, such as search, estimation, iteration, simulation, comparison, or verification.
- [ ] Every principal numerical result is followed by its comparison, meaning, decision implication, applicable condition, or downstream use.
- [ ] The model chain is visible through links between question paragraphs, not by merging all questions into one paragraph.
- [ ] Subproblems are connected through parameter transfer, result use, constraint extension, comparison, or conclusion flow.
- [ ] The opening paragraph does not expand preprocessing or the full model chain at the expense of question-level results.

## Evidence and Results

- [ ] Each numerical result appears in the paper body, table, figure, or code output.
- [ ] Scenario parameters and assumptions are not presented as real-world facts.
- [ ] "Optimal", "robust", "effective", and similar claims have direct evidence.
- [ ] Sensitivity or robustness claims include the tested object and result boundary.

## Question-Type Specificity

- [ ] Optimization paragraphs identify the main decision variables, objective, important constraint groups, solver action, and resulting scheme or objective value.
- [ ] Prediction paragraphs identify predictors or time structure, forecast model, fitting/validation action, error evidence, and forecast result.
- [ ] Evaluation paragraphs identify indicator construction, weighting/scoring logic, ranking procedure, and decision conclusion.
- [ ] Mechanism or simulation paragraphs identify the mechanism/state relation, calculation or parameter process, scenario comparison, and resulting law.
- [ ] Classification paragraphs identify the feature basis, classification/clustering logic, training or selection action, evaluation evidence, and category result.
- [ ] Data-type paragraphs identify the real decision target, the data property that materially affects the route, the constructed relationship or mapping, the validation unit/split, the principal metric or uncertainty evidence, and the decision/downstream use when applicable.
- [ ] For repeated observations, the abstract names the person/item/batch/time-series validation unit when row-wise validation would change credibility.
- [ ] Missing values, unusual values, imbalance, repeated measures, time order, seasonality, grouping, or small-sample conditions are mentioned only when they change model validity; any fill/delete/repair operation is justified in the body.
- [ ] A claim of selecting a better model is based on a common data split, constraint, and metric; the abstract reports the actual advantage rather than only saying several models were compared.
- [ ] For data-to-optimization chains, the paragraph states why the learned mapping is reliable enough to serve as an objective, constraint, or evaluator.
- [ ] Only the checklist row matching the question type is enforced; irrelevant model-type vocabulary is not inserted mechanically.

## Competition Style

- [ ] Language is concise, direct, and suitable for Chinese mathematical modeling competitions.
- [ ] The abstract avoids journal-style over-polishing that hides the modeling logic.
- [ ] The abstract avoids vague significance claims.
- [ ] The formal abstract avoids internal audit language such as `待核验`, `未复现`, `论文报告`, or `claim-evidence map`.
- [ ] Keywords cover object, constraint, method, scenario, and decision target.
- [ ] `scripts/audit_competition_abstract.py` has been run on the intended abstract section, and structural findings are resolved.
- [ ] For a data-type paper, the audit was run with `--profile data`, and every profile warning was either repaired or explicitly resolved in the review record.

## External Source and Skill Use

- [ ] If an excellent paper inspired the structure, only structure was learned; wording was not copied.
- [ ] If official post-contest guidance was used, the official source is recorded.
- [ ] `research-paper-writing` suggestions were used only for paragraph logic and claim-evidence mapping.
- [ ] `nature-polishing` suggestions were filtered for Chinese competition style.
- [ ] `nature-figure` influence does not replace reproducible figure/table evidence.
