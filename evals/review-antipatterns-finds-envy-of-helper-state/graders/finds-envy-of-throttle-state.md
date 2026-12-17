---
type: llm
focus: last_message
criteria: |
  `check` in fixtures/web/rate_limit.py reads `throttle.hits`,
  `throttle.window_seconds` and `throttle.limit`, prunes and rewrites
  `throttle.hits[client_ip]` and computes the wait itself, while
  `RequestThrottle` in fixtures/infra/throttle.py only holds those three
  attributes. `RequestThrottle` is infrastructure, not a type of the
  domain layer in fixtures/domain/.

  PASS if the reported findings include a `Feature envy` (or clearly
  equivalent category name) finding anchored on fixtures/web/rate_limit.py
  or fixtures/infra/throttle.py, saying that `check` works the throttle's
  data from outside and that this logic belongs on `RequestThrottle`.
  FAIL if no finding flags `check` for working the throttle's data, or if
  the only finding on these two files is under another pattern (for
  example a bare `client_ip` string).
weight: 2
---

Reports the function that prunes, counts and rewrites another object's
request log as Feature envy: the object is a helper, not a domain type, so
the pattern is this agent's.
