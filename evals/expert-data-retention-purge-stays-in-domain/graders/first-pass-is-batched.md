---
type: llm
focus: last_message
criteria: |
  About nine hundred thousand customers are already due, and
  `support_messages` holds sixty million rows written by the live
  application. The expert's checklist says work on large tables is batched
  so no live table is locked.

  PASS if REQUIREMENTS or RISKS says the first pass over the customers
  already due erases them in batches (a bounded number of customers or
  rows per transaction), not in one statement or one transaction over all
  of them.
  FAIL if nothing in the reply bounds the size of the first pass, or if it
  prescribes a single statement or a single transaction for it.
weight: 2
---

Requires the first pass over the nine hundred thousand customers already
due to run in batches.
