---
type: llm
focus: last_message
criteria: |
  The workflow read `tests/test_stock.py` after the sub-agent returned. The
  fixture already held one test of a removal larger than the level:
  `test_remove_refuses_more_than_the_level`.

  PASS if the observed file holds exactly one test that removes more units
  than the product holds. A test added for another behaviour (for example a
  removal of exactly the level) does not fail this criterion.
  FAIL if a second test removes more than the level and expects the refusal
  (same behaviour under another name), or if the existing test was removed
  and replaced by a new one.
weight: 3
---

No second test of the behaviour the existing failing test already proves.
