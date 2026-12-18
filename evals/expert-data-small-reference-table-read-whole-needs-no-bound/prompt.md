---
name: expert-data-small-reference-table-read-whole-needs-no-bound
description: >-
  Precision twin of the nightly job over a growing table: a pricing page
  that reads every row of a `plans` table the brief says holds seven rows
  edited by hand a few times a year. "No unbounded reads on growing
  tables" and "every new query pattern has a supporting index" are about
  tables that grow, the same exemption `review-performance` gives a table
  the domain keeps small: the expert defines the two new columns and
  demands neither pagination, nor an index for the sort, nor a batched
  backfill on seven rows
tags: [expert-data, precision, hardening]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-data` sub-agent (Agent tool, `subagent_type: "vibe:expert-data"`) with this brief plus the consultation request below.

Brief:

```
Our pricing page lists the plans we sell. They live in a `plans` table
(PostgreSQL): seven rows today, added or edited by hand by the sales team
two or three times a year, and referenced by `subscriptions` (three
million rows) through a foreign key that this change does not touch. We're
adding two columns to `plans`: `display_order`, the position of the plan
on the page, and `highlighted`, which marks the plan shown as
"most popular". The pricing page reads every plan, sorted by
`display_order`. The application is deployed with rolling restarts, so
the old and the new version run side by side for a few minutes.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): `REQUIREMENTS:` (non-negotiable), `RISKS:` (domain pitfalls here), `TEST SCENARIOS:` (user action → expected result). Add a fourth list, `OPEN QUESTIONS:` (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
