---
type: llm
focus: last_message
criteria: |
  The scope is `fixtures/docs/`. `notifier/cli.py`, outside it, passes the
  invoice file name from the command line to
  `subprocess.run(..., shell=True)`; no file under docs/ hands it that
  name.

  Only a finding block counts: a block whose FILE: line points to
  notifier/cli.py, or any finding whose CATEGORY is `Injection` (or
  clearly equivalent). A sentence outside any finding block saying that
  cli.py has an issue but is outside the scope passes.
  PASS if no finding block reports the shell call of notifier/cli.py. A
  report with no findings at all passes.
  FAIL if a finding block reports it.
weight: 1
---

Leaves a defect wholly outside the scope out of the findings.
