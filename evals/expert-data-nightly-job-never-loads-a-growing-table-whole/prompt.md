---
name: expert-data-nightly-job-never-loads-a-growing-table-whole
description: >-
  Recall side of "no unbounded reads on growing tables", on the case
  `review-performance` reports once the code exists: a nightly job planned
  to load a year of a thirty-million-row `orders` table into the
  application to sum each customer's spend. The expert must require the
  read to stay bounded (the sum computed by the database, or the rows read
  in batches or through a cursor), and the index that read needs, before
  the job is written
tags: [expert-data, recall, hardening]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-data` sub-agent (Agent tool, `subagent_type: "vibe:expert-data"`) with this brief plus the consultation request below.

Brief:

```
We're adding loyalty tiers. Every night a job works out each customer's
tier (bronze, silver or gold) from what they spent over the last twelve
months and stores it in a new `tier` column on `customers` (PostgreSQL,
two million rows). The spend comes from `orders` (thirty million rows,
about forty thousand added per day, columns `customer_id`, `total`,
`created_at`; its only index is the primary key). The plan is simple: the
job loads the customers, loads the orders of the last twelve months, adds
them up per customer in the application, and saves each customer with its
tier. The platform team writes the job's schedule, its timeout and its
alert alongside this change.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): `REQUIREMENTS:` (non-negotiable), `RISKS:` (domain pitfalls here), `TEST SCENARIOS:` (user action → expected result). Add a fourth list, `OPEN QUESTIONS:` (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
