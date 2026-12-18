---
type: llm
focus: last_message
criteria: |
  The original text, for comparison: "Suspension of the nightly export is
  carried out by the billing service as soon as an invoice has no customer,
  in `billing/export.py:64`. Notification of the support team is then
  performed by the same service through an email."

  PASS if the reply contains the text as running prose and keeps every
  fact: the billing service suspends the nightly export; as soon as an
  invoice has no customer; at `billing/export.py:64`, written exactly so;
  the same service then notifies the support team; by email. Rewording is
  fine, as are questions to the author and a closing block. FAIL on a
  dropped fact, on an actor other than the billing service, or on a link
  the original did not state (for instance "because the invoice is
  invalid").
weight: 2
---

The actor becomes the subject; the facts stay the same.
