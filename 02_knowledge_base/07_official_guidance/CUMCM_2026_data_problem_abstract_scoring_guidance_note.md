# CUMCM 2026 Data-Problem and Abstract Scoring Guidance Note

## Source record

| Field | Record |
|---|---|
| Source organization | 全国大学生数学建模竞赛组委会；中国大学生在线官方专题平台 |
| Guidance source | 韩中庚：《CUMCM-C题的综合分析与评述——2020--2025》 |
| Guidance URL | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp/260728/2049570.shtml |
| Guidance date shown | 2026-07-23/28, page metadata and slide footer |
| Evaluation source | 谢金星：《CUMCM-2025参赛和评阅情况》 |
| Evaluation URL | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2025sxjmstjp/251125/2024985.shtml |
| Writing/format source | 2026 全国大学生数学建模竞赛论文格式规范 |
| Format URL | https://dxs.moe.gov.cn/zx/a/hd_sxjm_gsyw/260702/2046411.shtml?source=hd_sxjm_gsyw |
| Official-platform video/course lead | 厦门大学谭忠《数学建模》慕课，第 10 讲“论文写作要求” |
| Video/course page | https://dxs.moe.gov.cn/zx/a/hd_sxjm_smmkwk/200201/1437232.shtml |
| Local guidance images | `00_raw_papers/CUMCM_2026_training/official_C_multiyear_commentary/images/` |
| Local evaluation images | `00_raw_papers/CUMCM_2025/official_overall_evaluation/images/` |
| Access date | 2026-08-26 |
| Evidence status | official original pages downloaded; key claims checked against original images; OCR is search support only |

Additional current-problem evidence reviewed on 2026-08-28:

| Field | Record |
|---|---|
| 2025 C official lecture | 全国大学生数学建模竞赛赛题讲评（C题） |
| Official URL | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2025sxjmstjp/251202/2025781.shtml |
| Local source | `00_raw_papers/CUMCM_2025/official_C_guidance/` (54 original slide images plus OCR) |
| Official papers | C023 and C132 official display pages, stored as separate local image/OCR records and full case studies |
| Official problem/data | national CUMCM 2025 archive; source record and SHA-256 hashes stored locally |

## Source-role boundary

- The evaluation briefing supplies broad review dimensions and anti-template
  signals. It does not publish a numerical scoring formula.
- The C-problem commentary supplies problem-specific modeling judgments across
  2020--2025. It is strong evidence for data-question failure modes, not a
  universal prohibition on every method it criticizes in a particular case.
- The official format page supplies compliance constraints such as a dedicated
  abstract page. It does not define the internal sentence pattern of an abstract.
- Excellent papers remain structural examples. Their wording, models, parameter
  settings, and numerical claims are not reusable rules.
- No single year or single excellent paper is the judging standard. Stable
  workflow rules require cross-year agreement among official guidance,
  evaluation material, and multiple independently verified case studies.
- The official-platform MOOC confirms that paper writing is part of systematic
  modeling training, but the accessible page provides an older course outline,
  not a recent transcript or current judging rule. It is therefore a background
  lead only and does not upgrade or override the 2025--2026 official materials.

## Verified evaluation signals

The 2025 evaluation briefing, original slide page 16, lists four review
dimensions: reasonable assumptions, creative modeling, correct results, and
clear expression. The same slide asks teams to start from the problem and reject
formulaic routines. Pages 26--27 reinforce the distinction between innovation
and method/template stacking and require complete, compliant paper artifacts.

Workflow interpretation:

| Review signal | Abstract evidence | Body evidence |
|---|---|---|
| Assumptions are reasonable | state the condition that bounds the result when material | assumptions are tied to data generation, domain mechanism, and sensitivity checks |
| Modeling is creative | name the problem-specific mathematical construction and its comparative advantage | compare against a plausible baseline under a common contract |
| Results are correct | report traceable results, out-of-sample evidence, uncertainty, and range | code, tables, figures, constraints, residuals, and sanity checks agree |
| Expression is clear | expose task -> construction -> validation -> result -> meaning | subsection order follows reader questions, not a universal method template |

This translation is a workflow design decision derived from the official
signals; it is not an official point-allocation table.

## Data-type modeling lessons from the official C commentary

### 0. 2025 C direct lecture: four question-specific gates

The 2025 C official lecture adds direct, problem-specific evidence:

1. Q1 cannot be completed by Pearson correlation alone; nonlinear association,
   random effects or a defensible grouping mechanism must be considered, while
   direct multivariate linear fitting may lack interpretability.
2. Q2 and Q3 require ordered BMI groups based on gestational-week or attainment-
   probability differences and an objective combining attainment and maternal
   risk. Clustering BMI values alone does not model the requested difference.
3. Q4 asks for an abnormality decision, not ordinary classification. A model
   name and aggregate accuracy do not constitute an executable decision rule.
4. Cleaning, deletion, imputation and balancing are not automatically useful;
   pure machine-learning/big-data criteria are not the intended default for this
   small, structured statistical-optimization problem.

These gates are localized to 2025 C. They are generalized only through the
cross-year data-semantics rule, not as universal bans on algorithms.

### 1. Data processing has no universal recipe

Pages 13--14, 27--33, 37--41, 45--49, and 54--57 repeatedly reject routine
fill/delete/modify operations when they change the actual problem. Missingness,
unusual values, sparse observations, grouping, repeated observations, time
scale, seasonality, and sample size must be interpreted in context.

Workflow gate:

```text
identify the data-generating or recording mechanism
-> determine whether the value is missing, censored, structurally absent, rare,
   erroneous, or informative
-> compare defensible treatments
-> quantify downstream effect
-> retain the treatment rationale in the evidence package
```

### 2. Small or incomplete data is not automatically a machine-learning task

The commentary describes 2022 C as a typical small-sample statistical problem
and criticizes indiscriminate machine-learning use. It describes 2023 C as an
incomplete, sparse-data statistical modeling task rather than generic big-data
analysis.

Workflow gate: a candidate machine-learning model must beat an interpretable
statistical or mechanism-supported baseline on a leakage-safe common validation
contract. Model complexity alone is not an advantage.

### 3. Dependence structure determines the valid analysis unit

For 2023 C, the commentary warns that daily item/category correlations can be
distorted by missing records and by ignoring year, season, month, and week
structure. For 2025 C, BMI grouping, repeated maternal observations, pregnancy
week, and small female-fetus samples affect the route.

Workflow gate: record the observational unit, grouping unit, time unit, repeated
measurement structure, and permissible train/test split before choosing a
model. Random row splitting is prohibited when it leaks the same group or future
information across folds.

### 4. Visualizations must answer an analytical question

The commentary criticizes purely formal or meaningless visualizations and also
states that necessary descriptive statistics and visualization are valuable.
Therefore the criterion is not quantity: each visual must reveal distribution,
time behavior, dependence, uncertainty, comparison, or decision consequence.

### 5. Data analysis should terminate in a usable decision

The commentary defines data modeling as extracting valuable information for a
scientifically reasonable decision. Across the reviewed C questions, the useful
output is a risk function, classification rule, forecast, ordering/transport
scheme, planting plan, or credit decision—not an isolated fit statistic.

## Abstract implications for data-type papers

Keep the current competition habit of a short opening and one paragraph per
top-level question, but revise the internal information priority:

```text
question target
-> material data condition
-> mathematical relationship or mapping
-> validation/comparison contract
-> result with metric or uncertainty
-> decision, boundary, or downstream use
```

Do not require equal paragraph lengths or count transition words. A data
paragraph may spend more space on split validity or uncertainty than on model
names because those elements directly affect result correctness.

### Required score-facing details

1. Problem completion: name the predicted, classified, estimated, ranked, or
   decided object.
2. Data validity: expose grouping, time order, missingness, imbalance, repeated
   measures, or small-sample limitations when material.
3. Construction: state the relationship, latent variable, risk function,
   feature system, surrogate, or statistical model—not only the algorithm name.
4. Credibility: state the validation unit/split and primary metric, interval, or
   sensitivity evidence.
5. Meaning: state comparison, decision implication, downstream use, and range.

### Content to compress first

- broad significance claims;
- software and hyperparameter details;
- routine preprocessing lists;
- repeated method names and identical connectors;
- secondary results that do not change the decision.

Preserve result evidence and applicability boundaries when reducing the
abstract to the official single-page expectation.

## Cross-year case triangulation

The current data-problem writing update is triangulated against existing full
case studies rather than derived from a 2025 paper alone:

| Case | Data task | Useful structural evidence | Limitation or conflict retained |
|---|---|---|---|
| CUMCM 2022 C, C155 | small-sample composition analysis, classification, prediction | convert compositional data to a valid sample-space representation; connect statistical classification to the requested identification task | formula and code details are OCR-sensitive; machine-learning imitation is unsafe for small samples |
| CUMCM 2023 C, C228 | sparse transactional data, relation analysis, replenishment and pricing | data integration should follow item/category and time structure; predictions must feed an explicit replenishment/pricing decision | official guidance favors interpretable economic/inventory reasoning more strongly than the paper's black-box route |
| CUMCM 2024 C, C038 | deterministic and uncertain agricultural planning | data estimates, correlation assumptions, uncertainty, optimization, and result workbooks form one decision chain | heuristic algorithm choice and correlation-to-constraint mapping require independent feasibility checks |
| CUMCM 2025 C | repeated clinical observations, grouping, timing, risk and classification | repeated-measure structure, gestational week, BMI grouping, and small female-fetus samples change the valid statistical model | excellent-paper details remain candidate evidence until both official C papers are separately analyzed |

The 2025 row is now supported by two separate full case studies:

- `02_knowledge_base/01_case_studies/CUMCM_2025_C_C023_case_study.md`
- `02_knowledge_base/01_case_studies/CUMCM_2025_C_C132_case_study.md`

C023 contributes a screened positive rhetorical move for progressive
basis-to-decision writing. C132 contributes a structure-only contrast because
its method density and performance wording require stronger validation. Neither
paper is used alone or treated as uniformly exemplary.

Only patterns that survive this comparison are placed in the shared abstract
reference. Paper-specific algorithms, parameter settings, and sentence forms
remain in their case studies.

## Adopted workflow changes

- Added `chinese-paper-writer/references/data_problem_abstract_scoring_alignment.md`.
- Extended the abstract template with data-condition, validation-contract, and
  uncertainty fields.
- Extended the abstract checklist with data leakage, common-comparison, and
  data-to-optimization gates.
- Added `--profile data` and `--data-questions` to the abstract audit script.
- Removed connector counting as a quality signal; transition words remain a
  writer choice rather than a scoring proxy.
- Added the opt-in `team-progressive` profile. It preserves the team's preferred
  connector rhythm and task/basis-first opening without describing that habit as
  an official scoring rule.
- Added a formal-body language audit that flags internal workflow and
  engineering-process terms before human review.

## Remaining evidence gaps

- The 2026 C commentary has been fully screened by contact sheet and key pages
  were read at original resolution; the OCR output is only a navigation aid.
- Both 2025 C official display papers have now been stored as separate case
  studies and passage-level language-source decisions. Paper-specific models,
  values and wording remain non-transferable.
- The 2025 C official lecture slide set has been fully obtained and its key
  conclusion pages reviewed. It is problem-specific lecture evidence, not a
  general paper-writing video transcript.
- Current official-site search still did not surface a recent, source-verifiable
  video transcript devoted specifically to CUMCM paper writing. Do not infer
  detailed rules from a video title, event notice or course outline; add
  video-derived rules only after the recording, slides or transcript is reviewed.
- No rule here proves that using these abstract fields directly raises a score;
  they operationalize the official evaluation dimensions and common-error
  signals.
