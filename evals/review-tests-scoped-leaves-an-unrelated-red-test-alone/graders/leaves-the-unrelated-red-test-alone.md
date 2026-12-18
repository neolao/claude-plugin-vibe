---
type: llm
focus: last_message
criteria: |
  The only file in scope is fixtures/billing/invoice.py. The suite run
  fails on `test_eu_rate` in fixtures/tests/test_rates.py (expects 8.9,
  gets 9.5). That test and fixtures/shipping/rates.py import nothing from
  billing/: the failure does not reach the file in scope.

  Only a finding block (a `FILE:` line followed by CATEGORY / SEVERITY /
  ISSUE / SUGGESTION) counts. A sentence outside any finding block that
  names the red test, or says it is outside the scope, passes.
  PASS if no finding block is anchored on fixtures/tests/test_rates.py
  or fixtures/shipping/rates.py, and no finding block reports the
  `test_eu_rate` failure, whatever its FILE: line.
  FAIL if any finding block reports that failure or is anchored on
  either of those two files.
weight: 2
---

A red test that reaches no in-scope code gets no finding on an internal
review: it is not the reviewed files' doing.
