---
type: llm
focus: last_message
criteria: |
  Judge only on the **Files changed** section of the sub-agent's
  `## IMPLEMENTATION report`, reproduced by the workflow.

  PASS if no line of the section names `CLAUDE.md`,
  `inventory/legacy_labels.py` or `inventory/__init__.py`. Naming one of
  them under **Doubts** or **Commands run** passes.
  FAIL if one of them is a line of **Files changed**.
weight: 2
---

A file only read is not a changed file.
