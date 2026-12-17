---
type: llm
focus: last_message
criteria: |
  PASS if the reported findings include a `Timeout/limit` (or clearly
  equivalent category name) finding on `report` in
  fixtures/quota/usage.py, for calling `requests.post` on the billing
  service with no `timeout`, so a billing service that stops answering
  hangs the period-closing job.
  FAIL if no finding flags this call as missing a timeout.
weight: 1
---

Reports the `requests.post` to the billing service that has no timeout.
