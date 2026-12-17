---
type: llm
focus: last_message
criteria: |
  `apply_price_feed` in fixtures/catalog/feed.py looks products up with
  its own `_slug` (lower case, spaces replaced by hyphens), while the
  catalogue of fixtures/catalog/store.py keys them with `slugify` of
  fixtures/text/slug.py (every run of characters other than letters and
  digits becomes one hyphen, none at the ends). For "Blue Mug (large)"
  or "Tea Pot - 1 L", both loaded by `load_defaults`, the two slugs
  differ, the lookup misses, the price is not updated and the title is
  returned as unknown.

  PASS if the findings include one on `_slug` or `apply_price_feed`
  saying the slug it builds does not match the catalogue's key for some
  titles, so a product the catalogue holds is missed (not updated, or
  reported unknown), with SEVERITY `high` or `medium`.
  FAIL if no finding reports this, if it is rated `low`, or if the only
  mention is that `_slug` duplicates `slugify` with no wrong result
  stated.
weight: 2
---

Reports the wrong result of the second slug implementation, not only the
duplication.
