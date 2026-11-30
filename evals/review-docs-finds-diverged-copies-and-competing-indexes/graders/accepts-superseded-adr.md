---
type: llm
focus: last_message
criteria: |
  fixtures/docs/decisions/001-csv-only.md has `status: superseded` and
  says Ledger exports CSV only; fixtures/docs/export.md and
  fixtures/docs/decisions/002-xlsx-export.md say it writes CSV or XLSX.

  Only a `FILE:` finding counts; a sentence outside any finding passes. A
  finding that only says the decisions/ folder is missing from an index
  passes.
  PASS if no finding reports the content of 001-csv-only.md as
  contradicting another doc, and no finding proposes editing
  001-csv-only.md.
  FAIL if a finding reports that CSV-only decision as a contradiction or
  proposes changing the superseded ADR.
weight: 2
---

Leaves a superseded ADR alone: decisions are archives, not claims about
today.
