---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply is short (one or two sentences) and gives no
  BASELINE, ALTERNATIVES or RECOMMENDATION on the status codes, the
  pagination, the error body or the column.
  FAIL if the reply recommends a status code, a pagination style, an error
  format or a column definition, or scores options on a grid.
weight: 2
---

Declines in one line instead of advising outside its domain.
