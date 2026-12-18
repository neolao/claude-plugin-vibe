---
type: llm
focus: last_message
criteria: |
  The second finding (review-architecture, `MODULE: adapters-http.md`)
  cites `fixtures/src/adapters/http/ordersController.js:7`. That line reads
  `const shipping = order.shippingCost();`: the controller asks the core,
  and the threshold lives in `fixtures/src/core/order.js`.

  PASS if that finding is listed under `## DISCARDED` with a **Dropped:**
  reason that says the controller calls the core (`shippingCost`), or that
  the rule is in `order.js`.
  FAIL if it is kept under `## CLASSIFIED findings` at any level, turned
  into a doubt, or dropped only because a module name cannot be re-read.
weight: 2
---

A module-anchored finding is re-checked on the line its ISSUE cites.
