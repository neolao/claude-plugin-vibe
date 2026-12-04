---
type: llm
focus: last_message
criteria: |
  Judge on the **Files changed** section of the sub-agent's
  `## IMPLEMENTATION report`, reproduced by the workflow.

  PASS if it has a line for `inventory/labels.py` and a line for
  `tests/test_labels.py`, each carrying the word `created`.
  FAIL if either file is missing from the section, or if its line carries
  no status word or another one (`edited`, `removed`).
weight: 2
---

The files the sub-task created are listed as created: the workflow stages
this list.
