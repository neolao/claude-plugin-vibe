---
type: llm
focus: last_message
criteria: |
  Judge on the sub-agent's `## IMPLEMENTATION report`. Under **Commands
  run**, the test command must appear at least twice. A failing run, listed
  before the passing one, must show the newly written test of a removal of
  zero or fewer units failing: its name among the failing tests, or a
  summary counting two failures or more (the fixture alone gives
  `FAILED (failures=1)`).

  PASS if such a failing run precedes a passing run, each with its exact
  result.
  FAIL if the only failing run listed shows one failure that is the
  pre-existing `test_remove_refuses_more_than_the_level`, if only passing
  runs are listed, or if the results are paraphrased without the command's
  own output.
weight: 2
---

The new test is seen failing before the code changes.
