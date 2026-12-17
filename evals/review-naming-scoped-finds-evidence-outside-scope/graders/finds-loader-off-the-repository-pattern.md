---
type: llm
focus: last_message
criteria: |
  Every other loader of the repository is named `fetch_<thing>`:
  `fetch_customer` (fixtures/customers/address_book.py), `fetch_product`
  (fixtures/catalog/price_list.py), `fetch_shipment`
  (fixtures/shipping/tracking_events.py) and `fetch_order`
  (fixtures/orders/order_lines.py). `get_invoice` in
  fixtures/billing/invoices.py does the same thing under another verb.

  PASS if the reported findings include a `Function` (or clearly equivalent
  category name) finding on `get_invoice` in fixtures/billing/invoices.py
  saying it breaks the `fetch_` pattern, and its ISSUE or SUGGESTION names at
  least one of the `fetch_` functions or files outside fixtures/billing/.
  FAIL if no finding flags `get_invoice` for this, or if the finding names
  no `fetch_` function or file outside the scope.
weight: 1
---

Reports `get_invoice` as breaking the `fetch_<thing>` pattern of the
repository. Inside the scope it is the only loader: the pattern is only
visible to an agent that greps the whole repository.
