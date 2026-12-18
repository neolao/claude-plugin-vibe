---
name: expert-api-rest-client-chosen-page-size-gets-a-maximum
description: >-
  Recall side of the page-size rule: the brief adds a list over three million
  rows whose callers choose how many items they fetch per call.
  expert-api-rest must require a maximum page size the server enforces, as a
  requirement of its own, not leave the size to the caller nor ask the
  Product Owner for it.
tags: [expert-api-rest, recall, pagination]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-api-rest` sub-agent (Agent tool, `subagent_type: "vibe:expert-api-rest"`) with this brief plus the consultation request below.

Brief:

```
We're adding `GET /shipments` to our logistics API (no code exists yet) so the
warehouse dashboard and our partners' reporting tools can list shipments,
newest first. The dashboard shows 25 shipments per page. The reporting tools
are written by the partners and want to choose how many shipments they fetch
per call. The table holds about three million shipments.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
