# Enhanced Competition Language Quality Rubric

Use this rubric to judge whether a revised Chinese mathematical-modeling
section is materially better than a merely readable draft.

The target is filtered, enhanced competition prose: concise, evidence-led,
natural, and technically precise. It is not raw imitation of any official
paper and not journal-style ornamentation.

## Eight Dimensions

Score each dimension from 0 to 4.

| Dimension | 0-1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Task And Claim Clarity | task or claim is missing | claim is identifiable | claim and section job are clear | claim, decision purpose, and reader question are immediately clear |
| Sentence-Group Progression | list-like or disconnected | basic order exists | each sentence advances the paragraph | progression creates a compact argument with no dead sentence |
| Model And Formula Explanation | names or narrates formulas | states basic role | explains why construction fits the task | explains construction, role, tradeoff, and downstream use |
| Evidence Interpretation | reports values only | gives limited meaning | compares and interprets evidence | connects evidence, mechanism, decision, and boundary |
| Concision And Information Density | verbose or empty | readable with redundancy | concise and sufficiently detailed | every sentence adds necessary reasoning or evidence |
| Terminology And Academic Register | unstable or casual | mostly consistent | precise and competition-appropriate | precise, natural, and free of artificial academic decoration |
| Boundary And Overclaim Control | unsupported strong claims | some boundary language | claims match evidence | evidence strength, uncertainty, and applicability are explicitly calibrated |
| Competition-Style Naturalness | mechanical or audit-like | understandable | fluent competition prose | fluent, persuasive, and easy to review under contest conditions |

## Hard Fails

Any hard fail blocks release regardless of score:

- copied or lightly paraphrased excellent-paper wording;
- invented evidence, results, citations, or comparisons;
- unsupported claims such as “性能良好”, “准确率高”, or “较为合理”;
- formula narration without explaining modeling purpose;
- algorithm-name lists without solving actions;
- figures or tables mentioned without interpretation;
- internal audit, interface, prompt, or workflow language left in formal prose;
- a conclusion stronger than the available evidence.

## Paired Comparison Gate

Compare a baseline draft and an enhanced draft using the same fact and evidence
packet. An enhanced draft may pass the language release gate only when:

1. no hard fail remains;
2. total score is at least 26 out of 32;
3. every dimension scores at least 2;
4. the enhanced draft beats the baseline by at least 4 points;
5. evidence interpretation and boundary control score at least 3;
6. human review accepts the enhanced draft.

Mechanical checks verify packet completeness and thresholds. They do not
establish naturalness or persuasiveness.
