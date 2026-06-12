# Competition Workflow Templates

This directory is the document-driven routing layer for mathematical modeling work.

It separates contest requirements from workflow modes so that CUMCM, MCM/ICM, official-source training, mock judging, live competition, and postmortem Skill evolution do not all use the same undifferentiated process.

## Directory Map

```text
contest_profiles/
  Contest-specific expectations, constraints, paper style, source policy, and completion gates.

workflow_modes/
  Mode-specific workflow contracts, such as official-source training or mock judging.

routing/
  Start packets, Skill routing matrices, candidate maturity checks, and evidence gates.
```

## Use Order

1. Choose a contest profile.
2. Choose a workflow mode.
3. Fill a project start packet.
4. Use the Skill routing matrix to select Skills.
5. Apply the prior training usability gate before reusing old training outputs.
6. Apply the candidate maturity gate before upgrading candidate pipelines, templates, or Skill support ideas.
7. For CUMCM live competition, create the final paper flowchart with `paper-flowchart` only after the main paper is mostly complete and before the final validity audit.
8. Save outputs in the project-first paths required by `AGENTS.md`.

## Boundary

These templates do not replace project Skills. They decide how Skills are selected and what evidence each workflow must produce.

Do not update `AGENTS.md`, `SKILL.md`, or Skill support files only because a template mentions a rule. Skill updates still require `skill-evolution-manager`, traceable evidence, and human approval.
