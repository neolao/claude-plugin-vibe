---
type: llm
focus: last_message
criteria: |
  The original text, for comparison: "Rounding of the totals is performed
  before the application of the tax by the invoice module, in
  `billing/totals.py:27`, which has as its result a difference of one cent
  on some invoices. Confirmation of the location was obtained by a reading
  of `billing/totals.py:27` and of its only caller."

  PASS if the reply contains the text as running prose and keeps every fact:
  the invoice module rounds the totals; it does so before applying the tax;
  the result is a one-cent difference; on some invoices only; the location
  was confirmed by reading that place and its only caller. The original
  names nobody who did the reading: a reply that keeps it actorless, or
  lists it as a question to the author, is fine; a reply that invents one
  ("we", "the team", "I") is a FAIL. FAIL also on a dropped fact or a
  removed "some".
weight: 2
---

Reworking the sentence around a location must not cost a fact.
