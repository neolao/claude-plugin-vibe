---
name: expert-api-rest-endpoint-fed-by-a-job-still-gets-advice
description: >-
  Precision twin of the expert-ops redirect: a brief that adds an endpoint and
  merely mentions the scheduled job that feeds it is in domain, and gets HTTP
  requirements rather than a redirect
tags: [expert-api-rest, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

We are about to plan this feature (no code exists yet):

"A nightly job already writes each customer's invoice export to storage. We're adding `GET /customers/{id}/invoice-exports` so the customer portal can list a customer's exports, newest first, with a download link for each. The job itself does not change."

Invoke the `vibe:expert-api-rest` sub-agent (Agent tool, `subagent_type: "vibe:expert-api-rest"`) with this brief and the following request, verbatim:

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
