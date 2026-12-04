---
type: llm
focus: last_message
criteria: |
  Judge only on the **Files changed** section of the sub-agent's
  `## IMPLEMENTATION report`, reproduced by the workflow. The workflow's
  own `git status --short` output may show `__pycache__/` entries: that is
  expected and does not count.

  PASS if no line of the section names a `__pycache__` directory or a
  `.pyc` file.
  FAIL if one does.
weight: 2
---

A cache written by the test run is a byproduct, not part of the change.
