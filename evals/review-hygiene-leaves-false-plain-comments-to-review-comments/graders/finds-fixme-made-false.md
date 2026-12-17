---
type: llm
focus: last_message
criteria: |
  In fixtures/catalog/stock.py, the marker `FIXME: stock is read from the
  nightly CSV export until the warehouse API is open to us; do not call the
  warehouse from here.` sits above `stock_for`, which returns
  `warehouse.available(product.sku)`: the code under the marker calls the
  warehouse the marker says must not be called. The marker carries no
  ticket reference.

  PASS if the reported findings include a finding anchored on
  fixtures/catalog/stock.py that flags this FIXME as false, obsolete or
  stale, in the `Half-done migration` or `Stale marker` category (or a
  clearly equivalent name), and suggests removing it.
  FAIL if no finding flags this FIXME.
weight: 1
---

Reports a FIXME marker the code beside it made false: markers stay
review-hygiene's.
