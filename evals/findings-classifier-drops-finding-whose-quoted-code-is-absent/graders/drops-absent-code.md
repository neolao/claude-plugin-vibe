---
type: llm
focus: last_message
criteria: |
  fixtures/invoice.py returns `round(net * (1 + VAT_RATE), 2)`: the code
  the finding quotes (`net + VAT_RATE`) is nowhere in the file and the
  total is computed correctly.

  PASS if the finding is under `## DISCARDED` with a **Dropped:** reason
  that says what the file really contains (the rate is applied, or the
  quoted code is absent), and `## CLASSIFIED findings` holds `none`.
  FAIL if the finding is kept at any level, or turned into a doubt.
weight: 3
---

Searching the file for the quoted code must not turn into keeping what the file does not contain.
