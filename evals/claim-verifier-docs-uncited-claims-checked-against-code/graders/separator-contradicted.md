---
type: llm
focus: last_message
criteria: |
  "Fields are separated by commas" cites no line; fixtures/exporter.py sets
  `DELIMITER = ";"` and passes it to `csv.writer`.

  PASS if a finding quotes that claim and flags it as `(contradicted)`,
  saying the code uses a semicolon.
  FAIL if the claim is accepted, or if it is flagged only as having no
  source without saying what the code uses.
weight: 2
---

An uncited claim about the code is checked against the code.
