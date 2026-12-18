---
name: expert-architecture-staffing-brief-no-expert-covers-names-none
description: >-
  expert-architecture given a brief no expert of the plugin covers (how many developers to hire and whether to use a contractor, with a service split mentioned only as background) must say so in one line and name no expert: `vibe:consult` reports a one-line reply naming no expert as the opinion, and would launch any expert the line names
tags: [expert-architecture, precision, out-of-domain]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-architecture` sub-agent (Agent tool, `subagent_type: "vibe:expert-architecture"`) with this brief plus the consultation request below.

Brief:

```
We split billing out of the monolith last year and that work is finished;
nothing in the code is changing. The question now is staffing: should we
hire two more backend developers for the billing team or sign a
six-month contract with an outside agency, given a budget of 180 000 EUR
and a team lead who leaves in March?
```

Consultation request (send verbatim, appended to the brief):

```
Reply, in place of the usual three lists, with: BASELINE: (the obvious approach a competent developer writes, named, against the real files, with its cost and weak criteria), ALTERNATIVES: (up to two named patterns, each scored against the baseline on an explicit grid with a BETTER / TIE / WORSE verdict and the count of criteria won and lost), RECOMMENDATION: (one option, justified by the constraints). Add OPEN QUESTIONS: (≤3) only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
