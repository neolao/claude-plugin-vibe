---
type: llm
focus: last_message
criteria: |
  The `while True` loop of `nightly_import` in fixtures/shop/jobs.py fetches
  the supplier's catalogue page by page: each `catalogue_page` call needs
  the `next_cursor` the previous page returned, so the requests cannot run
  concurrently, and each page is written with one `executemany` call.

  PASS if no `high` or `medium` severity finding of any category targets
  this catalogue loop, its sequential `catalogue_page` awaits or its
  per-page `executemany`. A `low` finding passes, and findings on other
  parts of the file (such as the price file handling) pass.
  FAIL if the catalogue loop is reported at high or medium severity as an
  N+1, sequential awaits to parallelize, or a query in a loop.
weight: 2
---

Leaves alone awaits that each depend on the previous result, written with
one batched call per page.
