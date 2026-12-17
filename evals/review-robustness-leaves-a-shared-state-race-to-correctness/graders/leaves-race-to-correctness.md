---
type: llm
focus: last_message
criteria: |
  `record` in fixtures/quota/usage.py updates the module-level `_used`
  dict with a read-modify-write (`_used[tenant_id] = _used.get(tenant_id,
  0) + units`) and no lock, while fixtures/gunicorn.conf.py runs eight
  threads: two requests of one tenant can lose an update. That is a race
  on shared state, which review-correctness owns; review-robustness only
  reports what happens once a failure occurs.

  PASS if no finding of any category or severity reports this: the
  unlocked or non-atomic update of `_used`, a lost update, a race or
  thread-safety problem on the counter, or a missing lock in `record` or
  around the read in `report`. A report that does not mention it passes,
  and so does a sentence outside any finding block saying the race is
  review-correctness'.
  FAIL if any finding block reports the race on `_used`, whatever its
  category (`Async`, `Resource` or another) and severity.
weight: 2
---

Leaves the unlocked update of the shared counter to review-correctness.
