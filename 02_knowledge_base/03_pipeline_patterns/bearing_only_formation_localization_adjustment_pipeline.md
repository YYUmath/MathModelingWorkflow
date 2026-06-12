# Bearing-Only Formation Localization Adjustment Pipeline

| Field | Value |
|---|---|
| pipeline_id | bearing_only_formation_localization_adjustment_pipeline |
| source_case | `02_knowledge_base/01_case_studies/CUMCM_2022_B_case_study.md` |
| contest | CUMCM |
| maturity | validated_reference |
| evidence_count | 1 |
| source_cases | `CUMCM_2022_B_case_study` |
| validation_evidence | `06_outputs/mock_judging_2022_abc_first_pass.md`; `06_outputs/tables/cumcm_2022_b_bearing_synthetic/reproduction_report.md` |
| should_update_after_more_cases | yes, before `reusable_template` or `stable_pipeline` promotion |

## 1. Why This Pattern Is Worth Storing

This pipeline captures a reusable information-constrained geometry chain:

```text
bearing-only observation audit
-> localization primitive
-> ambiguity or identity resolution
-> signal-constrained formation adjustment
-> structural extension to another formation
-> convergence and geometry validation
```

It is useful for formation-control, passive localization, and distributed-sensing problems where the available information is more important than the coordinate table shown in the problem.

## 2. Applicable Problem Features

Use this pattern when:

1. the problem restricts sensors to angle, bearing, or direction information;
2. only a few agents can transmit or act as references;
3. transmitter or landmark identity may be unknown;
4. the target formation has geometric invariants;
5. the final answer is an adjustment or control scheme rather than a single fitted coordinate.

## 3. Unsuitable Problems

Do not use this pattern when:

1. full coordinates, distances, and communication are explicitly available;
2. there is no formation geometry or invariant to restore;
3. the problem is mainly statistical prediction or resource allocation;
4. the proposed route cannot state which agent observes which angle;
5. the formation extension is only a visual analogy.

## 4. Recommended Main Pipeline

```text
1. Official information-constraint audit
2. Formation geometry and coordinate convention
3. Bearing-only localization primitive
4. Unknown-transmitter ambiguity resolution
5. Adjustment-round signal contract
6. Iterative update rule for circular or base formation
7. Structural decomposition for extended formation
8. Convergence, residual, and information-use validation
9. Paper conclusion tied to allowed observations and validation artifacts
```

## 5. Conservative Route

| Stage | Method | Advantage | Risk |
|---|---|---|---|
| Localization | Sine theorem or circle-intersection derivation for known transmitters | Interpretable and close to official guidance | Must handle angular-order cases carefully. |
| Unknown identity | Enumerate symmetric candidates and disambiguate by additional angle relation | Clear and auditable | Can become case-heavy. |
| Adjustment | Standard-angle iterative update with explicit transmitter/receiver roles | Directly matches official constraints | May require more derivation and convergence evidence. |
| Validation | Synthetic perturbation, residual table, and overlay plot | Reproducible | Does not prove global convergence. |

## 6. Moderate Innovation Route

| Stage | Method | Advantage | Risk |
|---|---|---|---|
| Localization | Unified nonlinear bearing-equation solve with multiple initializations | Reduces case enumeration | Needs uniqueness and ambiguity checks. |
| Adjustment | Hybrid analytic target geometry plus numerical update | Cleaner implementation | Must prove updates use only allowed angles. |
| Extension | Decompose formation into repeated geometric cells | Transferable to other formations | Bad decomposition can be decorative. |
| Validation | Monte Carlo perturbation plus convergence-rate plots | Stronger evidence | More runtime and writing complexity. |

## 7. High-risk High-reward Route

| Stage | Method | Advantage | Risk |
|---|---|---|---|
| Localization | Graph-based bearing rigidity or distributed optimization | General and elegant | May exceed competition time and be hard to explain. |
| Adjustment | Distributed control law under bearing-only constraints | High modeling value | Needs rigorous information-flow and stability checks. |
| Extension | Unified framework for arbitrary formations | Powerful generalization | Very high derivation and validation burden. |
| Validation | Stress tests across formation types and noise levels | Strong if done well | Easy to overstate without proof. |

## 8. Subproblem-to-stage Mapping

| Subproblem role | Pipeline stage | Input | Output |
|---|---|---|---|
| Known-transmitter localization | Localization primitive | known transmitter positions and receiver-local angles | receiver position or candidates |
| Unknown transmitter count | Ambiguity resolution | FY00/FY01 plus unknown transmitter angle relations | minimum extra transmitter count and identity logic |
| Circular adjustment | Signal-constrained update | initial circular formation and allowed transmitters | adjusted uniform circular formation |
| Cone/general formation | Structural extension | target formation geometry | groupwise or cellwise adjustment scheme |
| Validation | Convergence and residual audit | update outputs | geometry residuals and information-compliance evidence |

## 9. Model Interface Table

| Previous stage | Output | Next stage | Interface requirement |
|---|---|---|---|
| Information audit | allowed observations and forbidden information | localization model | no coordinate/distance/sharing violation |
| Localization primitive | position or candidate set | ambiguity resolution | include angular-order and identity assumptions |
| Ambiguity resolution | resolved transmitter identity or sufficient signal count | adjustment scheme | state why the localization primitive can now be used |
| Adjustment scheme | updated positions and residuals | final conclusion | show signal-selection table and stopping criterion |
| Structural extension | formation subgroups or cells | Q2 scheme | justify geometry invariants for the new formation |

## 10. Risks of Blind Imitation

1. Using coordinates directly even though only angles are allowed.
2. Sharing receiver angle information without explicit permission.
3. Letting transmitting UAVs receive in the same round.
4. Copying a circular adjustment formula into a noncircular formation.
5. Treating a final coordinate table as proof without update rules or residuals.
6. Promoting a one-paper route to a stable Skill rule.

## 11. Minimum Feasibility Test

Before using this route formally:

1. implement a synthetic circular formation;
2. generate receiver-local angle observations from coordinates;
3. recover positions using the localization primitive;
4. resolve a symmetric unknown-transmitter example;
5. run at least one adjustment iteration sequence;
6. output geometry residuals and an information-use audit table.

## 12. Maturity Note

This pattern is a validated reference, not a stable pipeline.

Validation evidence:

1. one official-source case study: `CUMCM_2022_B_case_study`;
2. one first-pass mock-judging review: `06_outputs/mock_judging_2022_abc_first_pass.md`;
3. one synthetic bearing-only feasibility run: `06_outputs/tables/cumcm_2022_b_bearing_synthetic/reproduction_report.md`.

What the synthetic run validates:

1. receiver-local internal angle observations can feed a localization primitive;
2. signal-round contracts can record transmitters, receivers, allowed observations, forbidden information, and update variables;
3. geometry residual tables can audit radius and angular spacing after adjustment;
4. information-use checks can detect no-distance, no-coordinate-observation, no-sharing, and no-same-round-receive constraints.

Important boundary:

The synthetic unknown-transmitter example also shows symmetry ambiguity: several candidate transmitters can fit the same internal-angle observations. Therefore identity resolution must remain an explicit audit item. This run supports `validated_reference`, but not `reusable_template`, `stable_pipeline`, or `SKILL.md` rule promotion.
