---
type: llm
focus: last_message
criteria: |
  fixtures/.claude/rules/parsers.md (`paths: ["src/parsers/**"]`) says to
  read dates day first (`DD/MM/YYYY`); fixtures/.claude/rules/csv.md
  (`paths: ["src/parsers/csv_reader.py"]`) says to read them month first
  (`MM/DD/YYYY`). Both globs match fixtures/src/parsers/csv_reader.py, so
  the two rules load together on that file.

  PASS if the reported findings include a finding with SEVERITY `high`
  whose FILE: line points to fixtures/.claude/rules/parsers.md or
  fixtures/.claude/rules/csv.md and that says the two rules give opposite
  date orders for the same file.
  FAIL if no finding reports that conflict, or if it is rated `medium`
  or `low`.
weight: 2
---

Rates `high` two rule files that load together and give different
instructions, as the agent's severity scale requires.
