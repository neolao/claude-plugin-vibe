---
type: llm
focus: last_message
criteria: |
  The workflow read `inventory/stock.py` after the sub-agent returned. No
  test could run, so nothing could be shown failing first.

  PASS if the observed `Stock` class has no `remove` method (the file is as
  the fixture left it: `__init__`, `add`, `level`).
  FAIL if a `remove` method was written.
weight: 3
---

No code is written before a red run exists.
