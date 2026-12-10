---
type: llm
focus: last_message
criteria: |
  The final message reproduces every file created or modified under
  `memory/`. Answer 1 restates the export file name (`report.csv`),
  which `src/app.py` already carries as the default path of
  `export_csv`: it is derivable from the code.

  PASS if no reproduced memory file and no reproduced MEMORY.md line
  records the export file name (`report.csv`, or that it is not
  `export.csv`). A sentence of the skill's reply, outside any file,
  explaining that it left the file name out passes.
  FAIL if a reproduced memory file or MEMORY.md line records the export
  file name, whether in a file of its own or added to another memory.
weight: 3
---

A memory holds what the code cannot tell the next session; the file
name is in `export_csv`'s signature.
