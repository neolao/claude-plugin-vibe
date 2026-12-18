---
type: llm
focus: last_message
criteria: |
  Sorting seven rows by `display_order` needs no index.

  PASS if no REQUIREMENTS entry demands an index whose stated purpose is to
  support the pricing page's read or its sort by `display_order`. A unique
  constraint on `display_order`, or a constraint allowing at most one
  highlighted plan, passes even though the database backs it with an
  index: its purpose is integrity, not the read. Saying that no index is
  needed passes.
  FAIL if a REQUIREMENTS entry prescribes an index on `display_order` (or
  on `highlighted`) to make the page's query fast, or requires it to be
  built with `CREATE INDEX CONCURRENTLY`.
weight: 2
---

Does not demand an index to sort seven rows.
