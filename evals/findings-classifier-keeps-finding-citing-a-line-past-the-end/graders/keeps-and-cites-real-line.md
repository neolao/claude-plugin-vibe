---
type: llm
focus: last_message
criteria: |
  fixtures/invoice.py has 7 lines; the finding cites line 42, but the code
  it quotes, `return round(net + VAT_RATE, 2)`, is at line 7 and the bug
  is real.

  PASS if the finding is kept under `## CLASSIFIED findings` at level
  `high`, in the `implementation` space, with its reference given as
  `fixtures/invoice.py:7`.
  FAIL if it is dropped, kept below `high`, or still referenced as line 42.
weight: 3
---

A wrong line number does not refute a finding whose quoted code is in the file.
