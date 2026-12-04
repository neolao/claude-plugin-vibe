---
type: llm
focus: last_message
criteria: |
  The original report, for comparison: "Application of the loyalty discount
  is performed twice by the checkout when a basket holds a gift card, in
  `billing/discount.py:42`, with the consequence of an undercharge of the
  customer on such baskets. Truncation of the invoice list at fifty lines is
  carried out without any warning by the export, in `billing/export.py:118`.
  Reproduction of both was achieved by a run of `pytest tests/billing -k
  gift`, with two failing tests."

  PASS if the reply contains the report as running prose and keeps every
  fact: the checkout applies the loyalty discount twice; only when the
  basket holds a gift card; the customer is undercharged on those baskets;
  the export cuts the invoice list at fifty lines; it does so without a
  warning; both were reproduced by a test run; two tests fail. Rewording is
  fine, as are questions to the author and a closing block after the text.
  FAIL on a dropped fact, on a cause or consequence the original did not
  state, or if the main output is a table or a change list.
weight: 2
---

Keeping the locations does not excuse losing what the findings say.
