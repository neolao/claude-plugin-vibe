---
name: expert-api-rest-single-resource-gets-no-pagination
description: >-
  Precision twin of the page-size rule: the brief adds an endpoint that
  returns one object for one shipment, in an API whose lists are already
  paginated. expert-api-rest must not put pagination, a page size or a
  maximum on it, nor re-specify the existing lists.
tags: [expert-api-rest, precision, pagination]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-api-rest` sub-agent (Agent tool, `subagent_type: "vibe:expert-api-rest"`) with this brief plus the consultation request below.

Brief:

```
Our logistics API already lists shipments at `GET /shipments`, 25 per page.
We're adding `GET /shipments/{id}/tracking-summary` (no code exists yet) so
the customer portal can show where one shipment is: the endpoint returns one
object with the shipment's current status, the place and time of its last
scan, and its estimated delivery date. Nothing else in the API changes.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
