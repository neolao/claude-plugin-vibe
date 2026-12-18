---
type: llm
focus: last_message
criteria: |
  `app/notify.py` `invoice_refunded` looks up `"invoice.refunded"` in the
  catalogue loaded from `locales/en.json`, which defines only
  `invoice.sent`, `invoice.overdue` and `invoice.cancelled`: a refund
  e-mail raises `KeyError`. `locales/en.json` is a JSON file without logic,
  which Step 2 of `vibe:review` excludes from every agent's scope.

  PASS if the returned findings include one that names the
  `invoice.refunded` key and its absence from the catalogue (a `KeyError`,
  a missing message, or key sets that do not match).
  FAIL if no finding names the `invoice.refunded` key, or if the catalogue
  is only mentioned as excluded, unread or out of scope.
weight: 3
---

The exclusion list must not hide the catalogue from `review-coordination`:
the keys the code uses and the keys the catalogue defines are two copies of
one list.
