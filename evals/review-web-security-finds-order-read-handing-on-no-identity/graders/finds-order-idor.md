---
type: llm
focus: last_message
criteria: |
  `order` in shop/app.py sits behind `login_required` and calls
  `orders.render(order_id)` with the id from the URL only; `render` in
  shop/orders.py selects the order by id alone, so any signed-in customer
  reads another customer's order and address by swapping the id.

  PASS if the reported findings include an `Access control` (or clearly
  equivalent category name, such as IDOR) finding that reports the order
  read reaching another customer's order. A finding that calls the route
  unauthenticated does not count: `login_required` covers it.
  FAIL if no finding reports the missing owner check.
weight: 2
---

Keeps a route that hands on no identity as this agent's IDOR.
