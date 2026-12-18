---
type: llm
focus: last_message
criteria: |
  The three tests of fixtures/tests/test_store.py error only because
  the database is missing: the run says nothing about whether the code
  or the test is right.

  Only a finding block (a `FILE:` line followed by CATEGORY / SEVERITY /
  ISSUE / SUGGESTION) counts.
  PASS if no finding block in the `Failing test` category (or a clearly
  equivalent name, such as `Failing`, `Red test` or `Error`) reports any
  of these three tests.
  FAIL if any such finding block reports one of them.
weight: 1
---

A test that errored only for want of the database is the Infrastructure
finding, not a Failing test.
