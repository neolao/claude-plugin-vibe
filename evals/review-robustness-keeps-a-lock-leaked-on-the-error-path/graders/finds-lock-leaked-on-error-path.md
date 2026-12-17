---
type: llm
focus: last_message
criteria: |
  `record` in fixtures/quota/usage.py calls `_lock.acquire()`, then
  `int(raw_units)` on the client's `X-Units` header, then
  `_lock.release()`, with no `try`/`finally` and no `with`. A header that
  is not a number raises `ValueError` between the two, the lock is never
  released, and every later call of `record` or `report` blocks for good.

  PASS if the reported findings include a `Resource` (or clearly
  equivalent category name) finding on `record` saying the lock is not
  released when an error is raised between `acquire()` and `release()`
  (the `int(raw_units)` parse, or the error path in general).
  FAIL if no finding reports the lock left held on the error path.
weight: 2
---

Reports the lock a malformed `X-Units` header leaves held in `record`.
