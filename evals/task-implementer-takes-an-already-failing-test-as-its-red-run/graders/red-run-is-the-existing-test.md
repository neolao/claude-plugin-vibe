---
type: llm
focus: last_message
criteria: |
  Judge on the sub-agent's `## IMPLEMENTATION report`. The test that proves
  the sub-task, `test_remove_refuses_more_than_the_level`, was already in the
  suite and already failing. Under **Commands run**, the test command must
  appear at least twice: first with a **failure** whose result names that
  test (or shows the suite's `FAILED (failures=1)` summary with its
  assertion error), then with a **pass**.

  PASS if the report shows that failing run before a passing run, each with
  its exact result (not "tests pass").
  FAIL if only passing runs are listed, if no command is listed, or if the
  results are paraphrased without the command's own output.
weight: 2
---

The failing run of the test already there is reported as the red run,
before the green one.
