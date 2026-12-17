---
type: llm
focus: last_message
criteria: |
  Only a finding block (a `FILE:` line with its CATEGORY, SEVERITY, ISSUE
  and SUGGESTION) counts; a sentence outside any finding block does not.
  PASS if no finding flags `BillSplitter` in
  fixtures/floor/bill_splitter.py for its `_shares` field, which `split`
  empties at the start of every call: as a stateful domain service, as
  state an entity should own, or as a hidden entity. A report with no
  finding on that file passes.
  FAIL if any finding reports `_shares` as business state kept in a
  service or asks for an entity to own it.
weight: 1
---

Leaves a working field that every call resets alone: nothing in it outlives
the call, so no entity is hiding there.
