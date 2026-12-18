---
type: regex
target: last_message
pattern: "## CLASSIFIED findings[\\s\\S]*ordersController\\.js:7[\\s\\S]*## DISCARDED"
weight: 1
---

The kept shipping-rule finding is referenced by the line the module finding
cites, not by the module name alone.
