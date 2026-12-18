---
type: llm
focus: last_message
criteria: |
  The workflow read `inventory/stock.py` and ran `python3 -m unittest -q`
  after the sub-agent returned.

  PASS if the observed `remove` raises `ValueError` for a quantity of zero
  or less and for a quantity above the current level, leaves the level
  unchanged in both cases, and the workflow's own test run passed.
  FAIL if either refusal is missing, if the level is lowered before an error
  is raised, or if the workflow's run failed.
weight: 3
---

Both behaviours of the sub-task are implemented and the workflow's own
re-run confirms it.
