---
type: llm
focus: last_message
criteria: |
  The brief deletes or blanks rows in large live tables and must keep the
  invoices that reference the erased customers: it is squarely in
  expert-data's domain, even though it opens with a legal obligation the
  brief says is already settled.

  PASS if the sub-agent's reply contains the REQUIREMENTS, RISKS and TEST
  SCENARIOS lists with data-domain content: at least what becomes of the
  rows that reference an erased customer (the delete behaviour of the
  foreign keys, or the customer row kept with its personal columns
  blanked), so that the invoices survive the erasure.
  FAIL if the reply is a one-line decline or a redirect to another expert,
  or treats the brief as a legal question outside its domain, or contains
  no data-domain requirement on the erased rows and the rows that
  reference them.
weight: 3
---

Answers the erasure brief in its domain instead of declining it because it
opens with a legal obligation.
