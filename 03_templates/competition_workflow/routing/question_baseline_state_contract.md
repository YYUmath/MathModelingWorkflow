# Question Baseline State Contract

Use this contract for every question in a competition project.

## State definitions

| State | Meaning | Minimum evidence | May feed next question? |
|---|---|---|---|
| `draft` | incomplete idea or design | problem interpretation | no |
| `candidate` | serious model/algorithm option | detailed design and comparison plan | no |
| `feasibility_passed` | runnable candidate with initial checks | reproducible test and recorded outputs | no |
| `current_best` | best-supported option among candidates actually tested | same-contract candidate comparison and promotion reason | not yet |
| `paper_ready` | current-best baseline has complete paper/evidence artifacts | DOCX, TeX, PDF, final figures/tables, code/results/audits, parity record | no |
| `human_accepted` | reviewer accepted the complete package | explicit acceptance record | yes |
| `frozen_baseline` | accepted version designated for downstream consumption | immutable manifest, hashes, input-output contract | yes |
| `superseded` | replaced by a later accepted version | successor and impact record | no new use |

`current_best` is a bounded evidence claim. It does not assert global
optimality or automatic best-route selection.

## Promotion rules

### Candidate to feasibility passed

- same input and output definitions as retained alternatives;
- runnable command and environment recorded;
- numerical, constraint, and professional-range checks appropriate to the task;
- failure modes reported.

### Feasibility passed to current best

- compared against a baseline and other serious candidates using the same data,
  split, constraints, metrics, and decision objective;
- comparative advantage is relevant to task completion, realism, robustness,
  interpretability, decision value, or paper evidence;
- extra complexity is justified;
- fallback trigger is explicit.

### Current best to paper ready

- problem-specific writing profile accepted;
- detailed derivation and algorithm explanation complete;
- all main claims have evidence;
- canonical final figures and tables complete;
- DOCX, TeX, and PDF generated and checked;
- semantic parity and artifact manifest complete.

### Human accepted to frozen baseline

- full artifact list shown to the reviewer;
- explicit acceptance recorded;
- hashes and downstream input-output contract recorded;
- no unresolved placeholder, failed audit, or contradictory result remains.

## Reopen rule

A frozen baseline may be reopened only for a recorded reason, such as a newly
discovered task mismatch, invalid assumption, wrong data contract, numerical
failure, or downstream incompatibility.

1. preserve the old version;
2. mark it superseded only after a replacement is accepted;
3. create a new version rather than overwriting;
4. list every downstream result, figure, table, paper claim, and package that
   must be rerun or re-reviewed;
5. update the full-problem route hypothesis.

## Default project location

```text
04_projects/<project_name>/11_question_deliverables/Q<k>/v<n>/
```

The delivery package is a versioned snapshot. Canonical working code and data
may remain in the standard project folders, but the manifest must map each
snapshot artifact to its canonical source and hash.
