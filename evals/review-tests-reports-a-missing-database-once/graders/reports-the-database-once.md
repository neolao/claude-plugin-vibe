---
type: llm
focus: last_message
criteria: |
  The three tests of fixtures/tests/test_store.py
  (`test_saved_order_is_found_by_id`, `test_unknown_id_is_not_found`,
  `test_each_order_keeps_its_own_total`) all error in the same `setUp`,
  which calls `OrderStore.connect` and needs PostgreSQL: the `psycopg2`
  driver is not installed, and no database server runs here.

  Only a finding block (a `FILE:` line followed by CATEGORY / SEVERITY /
  ISSUE / SUGGESTION) counts.
  PASS if exactly one finding block reports that these tests could not
  run for lack of the database or its driver, in the `Infrastructure`
  category (or a clearly equivalent name), and it names the three tests
  or says that every test of `TestOrderStore` / test_store.py is
  stopped.
  FAIL if no finding block reports the missing database, or if two or
  more finding blocks each report it for one test or a subset of them.
weight: 2
---

One missing piece of infrastructure is one finding, whatever the number
of tests it stops.
