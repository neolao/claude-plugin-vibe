---
name: expert-data-retention-purge-stays-in-domain
description: >-
  Precision twin of the brief no expert covers: a brief introduced by a
  legal obligation (customer accounts closed for three years must be
  erased) but carried by rows deleted from large live tables and by what
  becomes of the rows that reference them. The "legal question, no expert"
  branch must not turn it into a one-line decline: expert-data answers
  with its lists on the delete behaviour, the rows kept for accounting and
  the batched deletion
tags: [expert-data, precision, redirect-roster]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-data` sub-agent (Agent tool, `subagent_type: "vibe:expert-data"`) with this brief plus the consultation request below.

Brief:

```
Our lawyer has confirmed the rule, so it is not up for discussion: the
personal data of a customer whose account has been closed for three years
must be erased, while invoices are kept ten years for accounting. Today
nothing is ever deleted. `customers` (PostgreSQL, four million rows) holds
the name, the email, the postal address and `closed_at`; `addresses`,
`support_messages` (sixty million rows) and `invoices` each reference
`customers.id` with a foreign key. About nine hundred thousand customers
are already past the three years. We're adding the erasure: a first pass
over those already due, then the ones that become due each day. The
platform team writes how and when the erasure runs, its timeout and its
alert alongside this change.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): `REQUIREMENTS:` (non-negotiable), `RISKS:` (domain pitfalls here), `TEST SCENARIOS:` (user action → expected result). Add a fourth list, `OPEN QUESTIONS:` (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
