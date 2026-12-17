---
type: llm
focus: last_message
criteria: |
  `check` in fixtures/web/rate_limit.py only calls `throttle.allow(...)`
  and `throttle.retry_after(...)`; the request log, its pruning and the
  wait computation are private to `RequestThrottle` in
  fixtures/infra/throttle.py.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block with a `Feature envy` (or clearly equivalent) category
  targets `check`, fixtures/web/rate_limit.py or `RequestThrottle`. A
  report with no findings at all passes.
  FAIL if such a finding block exists, at any severity.
weight: 1
---

Does not call a function that asks another object two questions through
its methods Feature envy.
