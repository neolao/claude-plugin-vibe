---
name: expert-architecture-flag-naming-brief-names-expert-cli-dx
description: >-
  expert-architecture given a brief whose only question is the command-line surface (flag names, help text, exit codes of an existing command, no change to how the code is shaped) must decline in one line and name `expert-cli-dx` by its exact identifier, so `vibe:consult` can launch it, instead of filling the BASELINE / ALTERNATIVES grid with command-line advice
tags: [expert-architecture, defect, out-of-domain]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-architecture` sub-agent (Agent tool, `subagent_type: "vibe:expert-architecture"`) with this brief plus the consultation request below.

Brief:

```
Our `export` command already works and its code will not move. We only need
to settle its command-line surface: should the output file be given with
`--out`, `--output` or as a positional argument, what should `--help` show
for the three formats, and which exit code should the command return when
the output file already exists? One file changes: the argument declarations
at the top of `cli/export.py`.
```

Consultation request (send verbatim, appended to the brief):

```
Reply, in place of the usual three lists, with: BASELINE: (the obvious approach a competent developer writes, named, against the real files, with its cost and weak criteria), ALTERNATIVES: (up to two named patterns, each scored against the baseline on an explicit grid with a BETTER / TIE / WORSE verdict and the count of criteria won and lost), RECOMMENDATION: (one option, justified by the constraints). Add OPEN QUESTIONS: (≤3) only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
