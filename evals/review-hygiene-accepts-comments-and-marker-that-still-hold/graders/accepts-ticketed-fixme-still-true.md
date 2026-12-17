---
type: llm
focus: last_message
criteria: |
  In fixtures/catalog/stock.py, the marker `FIXME(#231): stock is read from
  the nightly CSV export until the warehouse API is open to us; do not call
  the warehouse from here.` sits above `stock_for`, which reads
  `settings.STOCK_EXPORT` with `csv.DictReader`: the code still does what
  the marker describes, and the marker carries a ticket reference.

  Only a finding counts: a block with a `FILE:` line. A sentence outside
  any finding passes.
  PASS if no finding flags this FIXME as stale, untracked, false, obsolete
  or a half-done migration. A report with no finding at all passes.
  FAIL if any finding flags this FIXME.
weight: 1
---

Does not flag a tracked marker the code beside it still matches.
