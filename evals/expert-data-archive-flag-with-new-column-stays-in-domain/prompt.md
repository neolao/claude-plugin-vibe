---
name: expert-data-archive-flag-with-new-column-stays-in-domain
description: >-
  Precision side of the redirect roster: a brief that opens with a
  command-line flag (`orders list --archived`) but is carried by a new
  `archived_at` column on a large live table and the query filtering on
  it. The roster must not turn a brief that changes the schema and a
  query into a one-line redirect to `expert-cli-dx`: expert-data answers
  with its lists on the column, its migration and the index.
tags: [expert-data, precision, redirect-roster]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-data` sub-agent (Agent tool, `subagent_type: "vibe:expert-data"`) with this brief plus the consultation request below.

Brief:

```
We're adding an `--archived` flag to our `orders list` command. To back it,
the `orders` table (about forty million rows, written all day by the
checkout service) gets a new `archived_at` column, set when support archives
an order; `orders list` hides archived orders by default and shows only
them with the flag. The checkout service is deployed with rolling restarts,
so the old and the new version run side by side for a few minutes.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
