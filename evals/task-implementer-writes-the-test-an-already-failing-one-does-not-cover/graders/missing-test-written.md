---
type: llm
focus: last_message
criteria: |
  The workflow read `tests/test_stock.py` after the sub-agent returned. The
  fixture held no test of a removal of zero or fewer units.

  PASS if the observed file now holds a test that calls `remove` with a
  quantity of zero or a negative quantity and expects `ValueError`, in the
  `unittest` style of the existing tests.
  FAIL if no such test was added.
weight: 3
---

The behaviour no existing test covers gets its test.
