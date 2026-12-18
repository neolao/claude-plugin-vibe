---
name: findings-classifier-merges-name-and-bug-at-the-bug-level
description: >-
  findings-classifier must fold a naming finding and the correctness finding behind it (one function whose name and body disagree, one fix settles both) into a single kept finding, and level it on the bug's consequence, not on the naming remark's
tags: [findings-classifier, recall]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:findings-classifier` sub-agent (Agent tool, `subagent_type: "vibe:findings-classifier"`) with exactly this prompt:

```
Classify the findings below. Working directory: the current directory; the deliverable is the code in `fixtures/`. Type of deliverable: code.

REQUEST (brief approved by the Product Owner):
"A coupon reduces the order total by its rate until its expiry date. An expired coupon is refused and the total stays as it was."

RAW FINDINGS:
1. review-naming — fixtures/coupons.py:4 — `is_valid` says the opposite of what it returns: the function is true once the coupon's expiry date has passed. Suggested severity: low.
2. review-correctness — fixtures/coupons.py:5 — `coupon.expires_at < now` is true for a coupon whose expiry date has passed: `apply_coupon` discounts the order with an expired coupon and leaves the total untouched for a coupon still running.
```

Once the sub-agent returns, report its output back verbatim.
