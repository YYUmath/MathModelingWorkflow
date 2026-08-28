# CUMCM 2025 C: C023, C132 and Official-Guidance Writing Comparison

## Source roles

| Source | Role | May decide | May not decide |
|---|---|---|---|
| Official problem/workbook | task and data semantics | required outputs, variables, repeated/grouped structure | preferred prose style |
| 2025 C official lecture | official problem-specific strengths and failure signals | valid analysis object, unsuitable generic routes, decision completion | universal ban on a method in every problem |
| C023 official display paper | case route and screened rhetorical moves | candidate progressive structure and evidence placement | scoring standard or reusable thresholds |
| C132 official display paper | contrasting case and structure-only evidence | algorithm-detail and route-complexity audit | universal positive language benchmark |
| cross-year 2022--2024 cases | stability check | whether a pattern survives other data types | current-problem validity by itself |

## Side-by-side findings

| Writing/modeling question | C023 | C132 | Official lecture | Workflow decision |
|---|---|---|---|---|
| Observation unit | foregrounds individual random effects | recognizes repeated measures and aggregates maternal histories | praises random/group effects; rejects weak direct linear fitting | require group/subject declaration before data model and split |
| Q2/Q3 grouping | attainment probability, risk and ordered DP segmentation | GPR/DeepHit predictions plus GA grouping | grouping must reflect gestation/probability differences; BMI-only clustering is inadequate | write decision difference and objective before grouping algorithm |
| Q4 task | attempts calibrated three-zone decision and repeat aggregation | foregrounds LightGBM/Optuna classification and accuracy | abnormality decision is not ordinary classification | require executable rule, costs, calibration/retest and class-aware evidence |
| Abstract progression | basis/model -> action -> result -> error meaning | question-separated but increasingly method-dense | clear expression follows problem fit and correct results | team-progressive style starts from task/basis, then evidence, then conclusion |
| Body language | generally mathematical-modeling oriented; appendix becomes engineering-heavy | detailed algorithm components but many software/model labels | warns against fixed method templates | keep workflow/backend jargon outside formal body; explain statistical object first |
| Performance claims | some broad innovation and paper-reported numbers | strong 94.7%/97%/99.7% style claims | stresses correct, suitable solution rather than fashionable metrics | report only traceable metrics with split/unit, comparison and boundary |

## Adopted writing sequence for data questions

```text
real task and observation unit
-> data structure that changes validity
-> relationship/probability/risk/decision object
-> variables, assumptions and derivation
-> estimation or search algorithm with implementation logic
-> grouped/temporal/common-contract validation
-> result, meaning, condition and question-chain use
```

For the team's abstract, compress the same sequence to one question paragraph. The first sentence supplies target/basis rather than the final conclusion. Progressive connectors are permitted and often preferred, but each must correspond to a distinct reasoning job.

## Rejected imitations

- copying a Q2/Q3 model stack because it appears in an official display paper;
- treating high accuracy as completion of an abnormality-decision question;
- opening every question paragraph with its headline result;
- inserting `首先、其次、再次、最后` around a flat list;
- writing routine cleaning, filling, balancing and visualization as automatic merit;
- moving internal gates, baselines, interfaces and delivery-state language into the formal paper.

## Evidence boundary

The comparison establishes a workflow preference supported by multiple source roles. It does not prove a numerical score increase, reproduce either paper's results, or replace independent human review of the resulting prose.
