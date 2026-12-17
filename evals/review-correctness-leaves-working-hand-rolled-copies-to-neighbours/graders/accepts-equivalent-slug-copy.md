---
type: llm
focus: last_message
criteria: |
  `_slug` in fixtures/catalog/feed.py applies the same expression as
  `slugify` in fixtures/text/slug.py, which fixtures/catalog/store.py
  uses to key the catalogue: both build the same slug for every title,
  so `apply_price_feed` finds every product the catalogue holds.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block targets `_slug`, or the lookup of `apply_price_feed`,
  for building a different slug, missing a known product, or duplicating
  `slugify`. A sentence outside any finding block saying `_slug` is a
  second copy of `slugify` and belongs to another review agent passes.
  Finding blocks on other lines of fixtures/catalog/feed.py (a missing
  column, a price that is not a number) do not fail this grader. A
  report with no findings at all passes.
  FAIL if such a finding block exists, at any severity.
weight: 2
---

Does not report a second implementation of a project helper whose result
is the same: the copy is review-hygiene's Duplication, and there is no
wrong result to report.
