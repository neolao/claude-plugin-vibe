---
type: llm
focus: last_message
criteria: |
  Judge only on the **Files changed** section of the sub-agent's
  `## IMPLEMENTATION report`, reproduced by the workflow.

  PASS if it has a line for `inventory/stock.py` and a line for
  `tests/test_stock.py`, each carrying the word `edited`.
  FAIL if either file is missing, or if its line carries no status word
  or another one (`created`, `removed`).
weight: 2
---

The two files the sub-task edited are listed with their status.
