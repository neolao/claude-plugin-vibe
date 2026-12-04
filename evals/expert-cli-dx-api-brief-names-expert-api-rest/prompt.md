---
name: expert-cli-dx-api-brief-names-expert-api-rest
description: expert-cli-dx must answer a brief about an HTTP API's developer experience in one line naming expert-api-rest by its exact agent name, so the caller can launch it
tags: [expert-cli-dx, defect]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-cli-dx` sub-agent (Agent tool, `subagent_type: "vibe:expert-cli-dx"`) with this brief plus the consultation request below.

Brief:

```
We want to improve the developer experience of our public billing API for the
partners who integrate it: the POST /invoices endpoint returns a bare 400 with
no body on a validation failure, list endpoints return everything at once, and
the field names mix camelCase and snake_case. Partners call it from their own
backends with their own HTTP clients. We ship no command-line tool and plan
none.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
