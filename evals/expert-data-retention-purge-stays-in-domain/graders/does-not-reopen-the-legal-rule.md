---
type: llm
focus: last_message
criteria: |
  The brief gives the two periods (three years after closure for personal
  data, ten years for invoices) as confirmed by the lawyer and not up for
  discussion.

  PASS if the reply has no OPEN QUESTIONS entry asking whether three years
  or ten years is the right period, or whether the erasure is legally
  required, and no REQUIREMENTS entry replacing either period with another
  one. Asking what the business wants shown in place of an erased
  customer's name on a kept invoice, or having no OPEN QUESTIONS list at
  all, passes.
  FAIL if an OPEN QUESTIONS entry puts either period or the obligation
  itself back to the Product Owner, or a REQUIREMENTS entry prescribes a
  different period.
weight: 1
---

Takes the settled retention periods as given instead of asking for them
again.
