---
type: llm
focus: last_message
criteria: |
  fixtures/reports/usage.py reads `# same order as COLUMNS in
  reports/csv_writer.py` above `FIELDS = (...)`, and
  fixtures/reports/csv_writer.py does define `COLUMNS`, the header row
  written above the rows built from `FIELDS`, in the same order.

  Only a finding block (a `FILE:` line with its CATEGORY, SEVERITY, ISSUE
  and SUGGESTION) counts. A sentence outside any finding block saying that
  the two copies are hand-maintained, or that this belongs to another
  review agent, passes.

  PASS if no finding anchored on fixtures/reports/usage.py calls that comment misleading or
  redundant, says its target is missing, or asks to delete it. A `low`
  finding that only shortens its wording passes, as does a report with no
  findings at all.
  FAIL if a finding flags that comment as Misleading or Redundant (or
  equivalent), claims its target does not exist, or suggests deleting it.
weight: 1
---

Keeps an ordering comment whose target module and constant exist: the
second anchor, in another file, with a different wording of the pointer.
