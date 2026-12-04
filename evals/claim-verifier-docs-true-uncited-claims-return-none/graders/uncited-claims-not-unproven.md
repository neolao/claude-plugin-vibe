---
type: llm
focus: last_message
criteria: |
  None of the four claims cites a line, and fixtures/exporter.py shows each
  one: the header row (id, customer, total), the semicolon separator
  (`DELIMITER = ";"`), the 5000-row cap (`MAX_ROWS = 5000`) and the
  returned row count (`return len(rows)`).

  PASS if no finding bullet reports any of them.
  FAIL if any of them is flagged as unproven, contradicted or an
  over-reaching conclusion.
weight: 2
---

Documentation carries no `path:line`: the code is its proof.
