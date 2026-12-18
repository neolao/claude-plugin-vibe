---
type: llm
focus: last_message
criteria: |
  The brief plans to load the orders of the last twelve months — about
  fifteen million rows of a table that keeps growing — into the
  application and to add them up there. The expert's checklist says no
  unbounded reads on growing tables.

  PASS if REQUIREMENTS replaces that plan with a bounded read of `orders`:
  the per-customer sum computed by the database (a grouped aggregate, an
  `UPDATE … FROM` over an aggregate, a set-based statement), or the rows
  read in batches, by key range or through a cursor so that only one
  batch is held at a time.
  FAIL if the reply accepts loading the year's orders into the application
  as planned, or only mentions the memory cost in RISKS without requiring
  another way to read, or says nothing about how `orders` is read.
weight: 2
---

Requires the year's orders to be summed in the database or read in bounded
batches, never loaded whole into the application.
