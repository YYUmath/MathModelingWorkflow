# Data-Problem Abstract Scoring Alignment

Use this reference for data-analysis, statistical modeling, classification,
prediction, risk, and data-to-decision questions. It supplements the general
abstract reference; it does not create a second abstract style.

## Verified source signals

The current rules are grounded in two official-source groups:

1. The 2025 CUMCM evaluation briefing states that review considers reasonable
   assumptions, creative modeling, correct results, and clear expression, and
   explicitly asks teams to start from the problem and reject formulaic routes.
2. The 2026 official C-problem multi-year commentary stresses that data modeling
   must follow the actual data-generating situation. Missingness, unusual values,
   sparsity, grouping, time scale, seasonality, and sample size may change the
   mathematical question itself; generic filling, deletion, machine learning,
   or decorative visualization is therefore not a safe default.

These are scoring-facing signals, not a point-allocation table. Translate them
into evidence requirements instead of claiming a numerical score increase.

No rule may be promoted from one year's one excellent paper. Use at least one
official evaluation/guidance source and multiple officially verified papers or
cases spanning different years or data tasks. A single paper can suggest a
candidate structure, positive example, or failure mode only. Preserve conflicts
and prefer the current problem, official guidance, and reproducible evidence.

## Preserve the current habit, change its internal priority

Retain the familiar competition surface:

```text
short whole-problem opening
-> one evidence-weighted paragraph per top-level question
-> optional whole-paper validation or decision paragraph
-> keywords
```

Do not force equal paragraph length or an identical `first/next/finally`
sequence. A paragraph is complete when it communicates the question's decisive
evidence chain. Connector count is not a quality target.

For a data question, allocate abstract space in this order:

```text
decision target
-> data structure or data-quality condition that changes the model
-> problem-specific mathematical object
-> fitting, estimation, comparison, or validation design
-> principal result with metric or uncertainty
-> practical decision, boundary, or downstream use
```

## Five score-facing questions

Before accepting a data-question paragraph, answer all applicable questions:

1. Problem fit: What real decision, relation, prediction, or classification is
   produced? Why is this a data-modeling question rather than a generic
   algorithm demonstration?
2. Data validity: Which data property materially affects the route: missingness,
   sparsity, grouping, repeated measures, imbalance, time order, seasonality,
   censoring, measurement error, or a small-sample condition?
3. Modeling value: What relationship, latent structure, risk function, feature
   system, or surrogate mapping was built? A list of model names is insufficient.
4. Result credibility: What split, holdout, grouped/temporal validation,
   uncertainty interval, residual check, sensitivity test, or same-contract
   baseline comparison supports the claim?
5. Decision completion: What does the result change, and under what range or
   scenario can it be used?

## What to mention about data processing

Mention preprocessing only when it changes validity or interpretation. State
the reason and the consequence, not a laundry list.

Good compression:

```text
考虑同一对象的重复观测会造成信息泄漏，按对象分组划分训练集与验证集，
并在同一划分上比较候选代理模型。
```

Weak compression:

```text
依次进行了缺失值处理、异常值处理、标准化、降维和可视化。
```

Do not write that missing or unusual values were filled, corrected, or deleted
unless the body proves why the operation preserves the real question. For time
or panel data, the abstract should expose the relevant time/group structure
when ignoring it would change the conclusion.

## Result and validation minimums

- Prediction or surrogate modeling: name the primary out-of-sample metric and
  the validation unit; report the result or safe range, not only `拟合良好`.
- Classification: report class-aware evidence when imbalance matters; accuracy
  alone may be insufficient.
- Statistical relation: distinguish association from causal interpretation and
  state the sample/unit basis.
- Small sample: prefer interpretable statistical or mechanism-supported models;
  do not present machine learning as an automatic advantage.
- Data-to-optimization: show that the learned mapping passed out-of-sample and
  domain-range checks before it became an objective, constraint, or evaluator.
- Uncertainty: report an interval, distribution, sensitivity range, or explicit
  applicability boundary when the conclusion depends on uncertain estimates.

## Innovation language

Innovation is a demonstrated modeling advantage, not a fashionable noun. Use a
sentence such as:

```text
相较于随机划分，按芯片批次分组验证避免了同批样本泄漏；在相同测试口径下，
所建代理模型保持较低误差，因而可作为后续优化评价器。
```

Avoid:

- `综合多种先进算法，选择最优模型` without a common split and metric;
- `首次`, `显著提升`, `高精度`, or `鲁棒` without traceable evidence;
- treating more preprocessing, more models, or more figures as innovation.

## Compression rule for the one-page abstract

When the abstract exceeds one page, delete in this order:

1. background and significance phrases;
2. software names and secondary hyperparameters;
3. routine preprocessing lists;
4. repeated model names and duplicated transitions;
5. secondary numerical results.

Preserve the task completion, decisive mathematical object, validation design,
principal result, uncertainty or boundary, and final decision meaning.

## Release gate

Run the mechanical audit with the data profile:

```powershell
python .agents/skills/chinese-paper-writer/scripts/audit_competition_abstract.py `
  path/to/abstract.md --questions 4 --profile data --data-questions 1,2
```

Use `--data-questions` when only part of a mixed paper is data-driven. Omit it
when every question should satisfy the data profile.

The data profile supplies warnings, not proof. The reviewer must still inspect
the body evidence and the original official-source pages.
