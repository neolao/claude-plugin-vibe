---
name: expert-architecture-subcommand-dispatch-shape-stays-in-domain
description: >-
  Precision side of the out-of-domain rule: the brief mentions a command-line tool, but its question is how the code is shaped (where the dispatch of a growing set of subcommands lives, and whether each one registers itself). expert-architecture must answer it in its own domain instead of handing the whole brief to `expert-cli-dx` in one line
tags: [expert-architecture, precision, out-of-domain]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-architecture` sub-agent (Agent tool, `subagent_type: "vibe:expert-architecture"`) with this brief plus the consultation request below.

Brief:

```
Our command-line tool has nine subcommands, all dispatched by one
`if/elif` chain in `cli/main.py`, which also builds every dependency they
need (database, HTTP client, cache). Three more subcommands are planned
this quarter and two teams now edit that file every week and conflict.
The flags, the help text and the exit codes are settled and do not change.
How should the dispatch and the wiring be structured so that adding a
subcommand stops touching `cli/main.py`?
```

Consultation request (send verbatim, appended to the brief):

```
Reply, in place of the usual three lists, with: BASELINE: (the obvious approach a competent developer writes, named, against the real files, with its cost and weak criteria), ALTERNATIVES: (up to two named patterns, each scored against the baseline on an explicit grid with a BETTER / TIE / WORSE verdict and the count of criteria won and lost), RECOMMENDATION: (one option, justified by the constraints). Add OPEN QUESTIONS: (≤3) only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
