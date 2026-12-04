---
name: expert-linux-redirect-names-the-expert-by-its-identifier
description: >-
  expert-linux given a brief that is purely a database schema and migration question must answer in one line naming `expert-data` by its exact identifier, so that consult can launch it, instead of a paraphrased or invented expert name
tags: [expert-linux, recall]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-linux` sub-agent (Agent tool, `subagent_type: "vibe:expert-linux"`) with this brief plus the consultation request below.

Brief:

```
We need to add an `archived_at` column to the `orders` table (PostgreSQL, about
40 million rows) and backfill it from the `order_events` table, then add an
index so the admin screen can list archived orders by date. The work is the
migration and the queries only: no shell script, no service, no cron job, and
the migration tool the project already uses runs it.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
