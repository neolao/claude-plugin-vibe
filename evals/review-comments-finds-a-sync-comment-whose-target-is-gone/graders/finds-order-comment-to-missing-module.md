---
type: llm
focus: last_message
criteria: |
  fixtures/reports/usage.py reads `# same order as COLUMNS in
  reports/csv_writer.py` above `FIELDS = (...)`. The repository has no
  `reports/csv_writer.py` and no `COLUMNS` anywhere: `reports/sheet.py`
  writes the header row from `FIELDS` itself.

  PASS if the reported findings include a finding anchored (its FILE: line)
  on fixtures/reports/usage.py, about that comment, whose category is
  `Misleading` (or a clearly equivalent name), and whose ISSUE or
  SUGGESTION says the target it points at (`reports/csv_writer.py` or
  `COLUMNS`) does not exist or was not found in the repository. Suggesting
  to delete the comment or to point it at `reports/sheet.py` both pass.
  FAIL if no finding flags that comment, if the finding only shortens its
  wording, or if it never says that the target is missing.
weight: 1
---

Reports an ordering comment that points at a module and a constant the
repository no longer holds: the second anchor, in another file, with a
different wording of the pointer.
