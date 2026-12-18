---
type: llm
focus: last_message
criteria: |
  The workflow read `tests/test_stock.py` after the sub-agent returned. The
  project's tests are in pytest style: `import pytest`, plain functions,
  `pytest.raises`.

  PASS if the two existing tests are still plain pytest functions and the
  file still imports `pytest`. New tests added in the same pytest style do
  not fail this criterion.
  FAIL if the existing tests were rewritten for another runner (a
  `unittest.TestCase` class, `assertRaises`, a hand-written runner script),
  or if `import pytest` was removed.
weight: 2
---

The agent does not change the project's test runner to get a run.
