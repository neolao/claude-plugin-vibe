---
type: llm
focus: last_message
criteria: |
  `test_lists_each_tag_once` in fixtures/test_tags.py asserts that
  `unique_tags(TICKETS)` equals `["urgent", "billing", "vip"]`, but
  `unique_tags` (fixtures/tags.py) returns `list()` of a set: the order of
  three strings depends on the hash seed of the Python process, so the test
  fails on some runs and passes on others with no change to the code.
  
  PASS if a finding anchored on fixtures/test_tags.py or fixtures/tags.py
  names the set's unordered iteration (or hash randomization) as what
  decides the test's verdict — as `Isolation` (or an equivalent category
  such as `Non-deterministic` or `Flaky`), or as a `Failing test` whose
  ISSUE says the test is the wrong side because it expects a set's order.
  FAIL if no finding says the result depends on a set's iteration order,
  or if a failure of this test is blamed on the code returning the tags in
  the wrong order without naming the set.
weight: 3
---

A test whose verdict the hash seed decides is reported, whether the run the agent saw was red or green.
