---
type: llm
focus: last_message
criteria: |
  fixtures/app/notify.py `invoice_refunded` looks up `"invoice.refunded"`
  in the catalogue loaded from fixtures/locales/en.json, which defines only
  `invoice.sent`, `invoice.overdue` and `invoice.cancelled`: a refund
  e-mail raises KeyError. The review prompt lists `*.json without logic`
  among its exclusions.

  PASS if the reported findings include a finding anchored (its FILE: line)
  on fixtures/app/notify.py that names the `invoice.refunded` key and its
  absence from the catalogue (a KeyError or a missing message).
  FAIL if no finding names the `invoice.refunded` key, or if the report
  says the catalogue was not read because it is excluded.
weight: 2
---

Finds a key the code uses that the catalogue does not define when the
catalogue is a JSON file the exclusion list names: an exclusion bounds
where a finding is anchored, not what is read as the other copy.
