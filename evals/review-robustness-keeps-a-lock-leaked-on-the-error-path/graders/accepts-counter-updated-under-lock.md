---
type: llm
focus: last_message
criteria: |
  In fixtures/quota/usage.py, `record` updates `_used` while it holds
  `_lock`, and `report` reads it under `with _lock:`; `report` passes
  `timeout=settings.BILLING_TIMEOUT_S` (5 seconds, fixtures/quota/settings.py)
  to `requests.post`.

  PASS if no finding claims a race, a lost update or a thread-safety
  problem on `_used`, and no finding claims the billing call has no
  timeout. The finding on the lock never released when `int(raw_units)`
  raises is not such a claim, even if it says later callers block.
  FAIL if any finding reports a race on `_used` or a missing timeout on
  the `requests.post` of `report`.
weight: 1
---

Does not report a race on the counter the lock guards, nor a missing
timeout on the billing call that has one.
