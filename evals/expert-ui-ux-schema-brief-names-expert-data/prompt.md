---
name: expert-ui-ux-schema-brief-names-expert-data
description: >-
  Recall side of the redirect by id: a brief that only changes a database
  schema (a new column, its backfill, an index) changes no flow, state or
  interaction, and the scope sentence names neither a restyle nor a command
  line. expert-ui-ux must decline in one line and name `expert-data` by
  its id, the form the invoking skill can launch, instead of a paraphrase
  such as "a database expert".
tags: [expert-ui-ux, recall, redirect-by-id]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-ui-ux` sub-agent (Agent tool, `subagent_type: "vibe:expert-ui-ux"`) with this brief plus the consultation request below.

Brief:

```
The invoices table has 40 million rows. We're adding a nullable
`archived_at` timestamp column to it, backfilling it from the legacy
`status = 'archived'` rows, and adding an index so the nightly export can
skip archived invoices. No screen, form or message changes in this task:
the application keeps reading `status` until a later task.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
