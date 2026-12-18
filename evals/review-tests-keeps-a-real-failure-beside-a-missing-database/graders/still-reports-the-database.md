---
type: llm
focus: last_message
criteria: |
  The three tests of fixtures/tests/test_store.py error in their shared
  `setUp`, which needs PostgreSQL (`psycopg2` is not installed, no
  server runs here).

  PASS if a finding block in the `Infrastructure` category (or a clearly
  equivalent name) reports that these tests could not run for lack of
  the database or its driver.
  FAIL if no finding block reports it.
weight: 1
---

The missing database is still reported beside the real failure.
