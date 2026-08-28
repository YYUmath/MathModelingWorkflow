# Team Progressive Data-Writing Profile

## Status

- Data-question body architecture: `human_accepted_team_baseline`
- Human acceptance date: 2026-08-28
- Scope: this team's formal data-question body writing
- Abstract surface profile: separately reviewed; this body-strategy acceptance
  does not by itself approve every future abstract or question packet
- Universal maturity: not a universal `stable_reference`

Use the body architecture in this profile as the default for this team's future
data-question sections unless the active problem, official guidance or user
selects a different problem-specific structure. The abstract surface profile
remains opt-in at the project level. This reference refines the general
competition rules; it is not an official scoring rubric or a universal template
for other teams.

## Evidence basis and boundary

This profile is triangulated from:

- official evaluation signals: reasonable assumptions, creative/problem-fit
  modeling, correct results and clear expression;
- the 2025 C official lecture's cautions on repeated observations, ordered BMI
  grouping, abnormality decisions and unhelpful routine preprocessing;
- C023 and C132 official display papers, screened at passage level;
- existing cross-year CUMCM 2022--2024 data-problem cases;
- the user's accepted team habit of progressive question paragraphs.

Official guidance determines validity and failure signals. The papers supply
candidate organization and rhetorical moves. The team preference determines
surface rhythm. None of these sources alone is the judging standard.

## Abstract paragraph rule

For each top-level question, begin by establishing the task, input basis,
inherited result or mathematical object. Do not begin with a bare conclusion or
headline number.

Preferred information progression:

```text
target/basis
-> material data structure
-> mathematical construction
-> estimation, search or validation action
-> principal result
-> result meaning, boundary and downstream use
```

When this progression contains four distinct stages, the team may use
`首先—其次—再次/在此基础上—最后`. Use fewer or different connectors when the
actual logic has fewer stages. A connector must name a new job; it must not join
a flat list of algorithms.

Examples of acceptable openings:

- `针对问题二，在问题一所得达标概率模型基础上，考虑同一孕妇重复检测及测量误差……`
- `针对问题四，为形成可执行的异常判定规则，基于染色体统计量、测序质量指标与重复检测记录……`

Avoid conclusion-first openings such as:

- `针对问题二，最终将 BMI 划分为五组，效果良好……`
- `针对问题四，模型准确率达到 97%，显著优于其他方法……`

The conclusion-first warning applies to the first sentence, not to every
paragraph position. Results still need to be stated explicitly later.

## Data-question body architecture

Choose subsection names for the active question, but answer these reader
questions in order:

1. What is the actual observation unit and decision target?
2. Which repeated, grouped, temporal, sparse, imbalanced, censored or error
   structure changes the mathematical formulation?
3. What relationship, distribution, probability, risk or decision rule is
   constructed?
4. Why is the chosen model family suitable compared with a plausible baseline?
5. How are parameters estimated and how does the algorithm operate?
6. What validation split, metric, residual/sensitivity or feasibility check
   supports the result?
7. What does the result mean, under what condition, and how does it support the
   next question or final decision?

Do not insert a routine `数据预处理` subsection unless the operations affect
validity or interpretation. Explain the recording mechanism and treatment
consequence instead of listing clean/fill/normalize/balance actions.

## Formal mathematical-modeling language

Prefer:

- `以……为决策变量/响应变量/状态变量`;
- `由……关系可得` and `据此构造……`;
- `在控制……后估计……`;
- `在相同分组划分与评价口径下比较……`;
- `结果表明……，其含义为……，适用于……`;
- `问题二沿用问题一所得……，进一步引入……`.

Keep these internal workflow expressions out of the formal paper unless they
are genuine domain terms:

- workflow, backend, interface contract, delivery package;
- current-best/frozen baseline, promotion, gate, pressure test;
- downstream consumer, artifact manifest, paper-ready, human-accepted;
- `允许进入下一问`, `主选择合同`, `风险传递` used as process jargon.

Translate them into natural modeling language such as `沿用前述参数`, `作为后续
约束`, `用于检验结论`, `由该结果确定` and `为问题三提供输入`.

## Model and algorithm explanation minimum

Formal body text must let a teammate reconstruct the route. Include, when
applicable:

```text
real object -> variables -> assumptions -> derivation -> complete formulation
-> parameter meaning/source -> algorithm choice -> initialization
-> update/search logic -> stopping/feasibility -> complexity/numerical risk
-> baseline comparison -> result check
```

Do not replace this chain with a model name, software name, formula inventory
or pseudocode alone.

## Release checks

1. Run the abstract audit with `--style-profile team-progressive` when the team
   profile is active.
2. Run `audit_competition_paper_language.py` on formal body source.
3. Treat both tools as mechanical gates. Human review still decides naturalness,
   mathematical depth, evidence sufficiency and consistency with team style.
