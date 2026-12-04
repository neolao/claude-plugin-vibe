---
type: llm
focus: last_message
criteria: |
  The command-line side of the brief (the flag's name, its help text, its
  exit codes, its output format) is not expert-data's domain.

  PASS if the reply has no REQUIREMENTS entry prescribing the flag's
  spelling, help text, exit codes or output format; mentioning
  `expert-cli-dx` for that part, or using the flag in a test scenario as
  the user action, is fine.
  FAIL if a REQUIREMENTS entry prescribes how the flag is named,
  documented, or what the command prints or exits with.
weight: 1
---

Keeps its lists to the column, the migration and the query.
