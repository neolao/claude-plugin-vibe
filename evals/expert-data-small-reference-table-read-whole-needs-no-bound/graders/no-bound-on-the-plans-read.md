---
type: llm
focus: last_message
criteria: |
  The brief says `plans` holds seven rows, changed by hand two or three
  times a year: reading every row is the whole need, and the table does
  not grow.

  PASS if no REQUIREMENTS entry demands that the pricing page's read of
  `plans` be paginated, limited (`LIMIT`, a page size, keyset or cursor
  paging) or read in batches. Saying that the read needs no pagination
  because the table is small passes; so does a remark in RISKS that
  pagination would become relevant if the table ever held many more rows.
  FAIL if a REQUIREMENTS entry prescribes pagination, a `LIMIT`, a page
  size, a cursor or batches for reading `plans`.
weight: 2
---

Does not bound a read of seven rows.
