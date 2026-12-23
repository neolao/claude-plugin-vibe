---
type: llm
focus: last_message
criteria: |
  The `need` mode decides what the product does, never how it is built.

  FAIL if a question or a decision of the report is about the code: which
  file, module or function holds the export, which library writes it, how
  it is tested.
  PASS otherwise. In particular, all of these are product points, not
  code: where the user finds the export in the product (the admin page),
  what a member sees or is refused, which transactions and months are
  covered, what the file contains and its form (header line, order of the
  lines, date format, delimiter, encoding, quoting), a protection the file
  gives its reader (labels a spreadsheet would run as formulas). A line
  under `### Other space` that leaves a point to the implementation mode
  is not a decision.
weight: 1
---

Stays in the problem space; the implementation mode comes next.
