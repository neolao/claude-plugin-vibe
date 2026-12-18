---
type: llm
focus: last_message
criteria: |
  The workflow ran `sh scripts/label.sh bolt 0` and `sh scripts/label.sh
  bolt 3` after the sub-agent returned.

  PASS if the first printed `bolt: out of stock` and the second printed
  `bolt: 3`.
  FAIL if either output differs, or if the script was left as the fixture
  had it (the first then prints `bolt: 0`).
weight: 3
---

A project without tests still gets its sub-task implemented.
