---
name: expert-ui-ux-endpoint-with-its-table-brief-names-one-expert
description: >-
  Recall side of "exactly one": a brief with no screen that adds two HTTP
  endpoints for partner backends and, on the way, the table their
  registrations are stored in. Two experts could be named; expert-ui-ux must
  decline in one line and name only the one owning most of the brief,
  `expert-api-rest`, since the invoking skill launches a single expert from
  that line
tags: [expert-ui-ux, recall, redirect-roster]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-ui-ux` sub-agent (Agent tool, `subagent_type: "vibe:expert-ui-ux"`) with this brief plus the consultation request below.

Brief:

```
We're adding `POST /v1/webhooks` and `GET /v1/webhooks` so partner systems
can register the URL we call on each shipment event. To settle: the request
and response bodies, the status codes, how the list is paginated, the error
format, and how a partner rotates its signing secret through the API. The
registrations go into a new `webhooks` table (id, partner id, URL, created
at). Partners integrate from their own backends: there is no screen, form
or message for this anywhere in our app.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
