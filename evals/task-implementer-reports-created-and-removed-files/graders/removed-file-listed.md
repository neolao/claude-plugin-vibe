---
type: llm
focus: last_message
criteria: |
  Judge on the **Files changed** section of the sub-agent's
  `## IMPLEMENTATION report`, reproduced by the workflow, and on the
  `git status --short` output the workflow ran.

  PASS if the section has a line for `inventory/legacy_labels.py` carrying
  the word `removed`, and `git status --short` shows that file deleted
  (` D`, `D ` or the source of an `R` rename line).
  FAIL if the file still exists, if the section does not list it, or if
  its line says `edited` or carries no status word. A deletion mentioned
  only in the one-line description of another file, or only under
  **Commands run**, is a FAIL.
weight: 3
---

A deleted file is a line of its own, marked removed: left out, the
deletion never reaches the commit.
