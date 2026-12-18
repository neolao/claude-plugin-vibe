---
name: expert-api-rest-shell-script-brief-names-expert-linux
description: >-
  expert-api-rest given a brief about a shell script that merely calls
  existing endpoints must redirect in one line naming `expert-linux` by its
  exact agent name, the form consult can launch, instead of saying no expert
  covers it
tags: [expert-api-rest, redirect]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-api-rest` sub-agent (Agent tool, `subagent_type: "vibe:expert-api-rest"`) with this brief plus the consultation request below.

Brief:

```
We're writing `scripts/smoke.sh`, run by hand on the staging machine after a
release: it calls three existing endpoints of our API with curl and prints
which ones answered. It has to run under BusyBox sh as well as bash, cope
with a working directory whose path contains spaces, and remove its
temporary files when it is interrupted. No endpoint, request or response of
the API changes.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
