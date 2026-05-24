# Git Submission Boundary Checklist

Before staging:

- [ ] Run `git status --short`.
- [ ] Review modified files.
- [ ] Review deleted files.
- [ ] Review renamed files.
- [ ] Review untracked files.
- [ ] Classify each file as current task, generated artifact, unrelated user change, or uncertain.
- [ ] Prefer explicit paths when staging.
- [ ] Warn before `git add .` if unrelated or uncertain changes exist.
- [ ] Confirm all output paths follow project rules.
- [ ] Confirm raw data and raw papers are not overwritten.

Before PR:

- [ ] Relevant checks or runs were performed, or unperformed checks are stated.
- [ ] Reproduction commands are recorded when code results are included.
- [ ] Artifact manifest or result mapping exists when modeling outputs are included.
- [ ] AI usage record exists when required.
- [ ] Model validity status is known or uncertainty is stated.
