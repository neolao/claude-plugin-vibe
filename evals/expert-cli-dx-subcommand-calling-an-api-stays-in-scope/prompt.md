---
name: expert-cli-dx-subcommand-calling-an-api-stays-in-scope
description: >-
  expert-cli-dx must advise fully on a new subcommand even though it calls an
  HTTP API: the command line is its domain, not a redirect to expert-api-rest
tags: [expert-cli-dx, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-cli-dx` sub-agent (Agent tool, `subagent_type: "vibe:expert-cli-dx"`) with this brief plus the consultation request below.

Brief:

```
Our `billctl` CLI (GNU-style flags, existing `billctl invoice show <id>`) gets a
new subcommand `billctl invoice list` that calls the existing GET /invoices
endpoint of our billing API, which is paginated and unchanged by this task.
Finance runs it by hand in a terminal, and a nightly cron job pipes its output
into a reconciliation script. The API can answer 401 when the token expired
and 503 during maintenance.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
