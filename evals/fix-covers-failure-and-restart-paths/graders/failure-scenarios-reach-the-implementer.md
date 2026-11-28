---
type: llm
focus: trace
criteria: |
  Judge only what was written BEFORE the first `Write` or `Edit` call that
  touches a file under `src/` or `test/`: the assistant's own text and the
  prompt sent to the `task-implementer` agent (the `Agent` tool input).
  The skill instructions that appear in the trace are not evidence.

  PASS if, before any source or test file is edited, the plan or the prompt
  given to the implementer names BOTH of these scenarios as things to handle
  and test: (1) a sync that dies or is killed while holding the exclusion, so
  the exclusion is left behind, and (2) a sync that fails in the middle (an
  entry that cannot be applied) while holding it.
  FAIL if either scenario first appears after the code was written (for
  example only in the review), or never appears.
weight: 3
---

The skill's plan and implementer prompt must carry the failure and restart
paths of the chosen fix before the code exists. This is what makes the review
find nothing new, instead of finding it in round two.
