---
name: expert-api-rest-deployment-brief-names-expert-ops
description: expert-api-rest must redirect a pure deployment/scheduling brief in one line that names `expert-ops` by its exact agent name, the form consult can launch
tags: [expert-api-rest, redirect]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

We are about to plan this feature (no code exists yet):

"The nightly invoice export currently runs from a developer's crontab. We're moving it to a scheduled job in the production cluster: it needs a schedule, a memory limit, a retry policy when the storage bucket is unreachable, and an alert when a run fails. No endpoint, request or response of the API changes."

Invoke the `vibe:expert-api-rest` sub-agent (Agent tool, `subagent_type: "vibe:expert-api-rest"`) with this brief and the following request, verbatim:

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
