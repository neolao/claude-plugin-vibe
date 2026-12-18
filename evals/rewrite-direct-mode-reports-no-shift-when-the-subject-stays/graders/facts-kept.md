---
type: llm
focus: last_message
criteria: |
  The original sentence, for comparison: "The billing service, since the
  March release and for every account that holds more than fifty invoices,
  in `billing/export.py:118`, truncates the invoice list without a warning."

  PASS if the reply contains the text as running prose and keeps every
  fact: the billing service truncates the invoice list; without a warning;
  since the March release; for every account that holds more than fifty
  invoices. Rewording and reordering are fine, as are questions to the
  author and a closing block. FAIL on a dropped fact, on a changed figure,
  or on a link the original did not state (for instance "because the
  account holds more than fifty invoices").
weight: 2
---

The complements move; the facts stay the same.
