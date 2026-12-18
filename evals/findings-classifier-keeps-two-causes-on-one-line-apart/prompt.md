---
name: findings-classifier-keeps-two-causes-on-one-line-apart
description: >-
  findings-classifier must keep apart a naming finding and a correctness finding raised on the same line for two different causes (fixing one leaves the other), each at its own level (precision side of findings-classifier-merges-name-and-bug-at-the-bug-level)
tags: [findings-classifier, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:findings-classifier` sub-agent (Agent tool, `subagent_type: "vibe:findings-classifier"`) with exactly this prompt:

```
Classify the findings below. Working directory: the current directory; the deliverable is the code in `fixtures/`. Type of deliverable: code.

REQUEST (brief approved by the Product Owner):
"A coupon reduces the order total by its rate until its expiry date. A coupon can be used at most `max_uses` times; after that it is refused and the total stays as it was."

RAW FINDINGS:
1. review-naming — fixtures/coupons.py:5 — the local `ok` does not say what it holds; return the expression directly, or name it `usable`. Suggested severity: low.
2. review-correctness — fixtures/coupons.py:5 — `coupon.uses < coupon.max_uses + 1` is still true for a coupon already used `max_uses` times: `apply_coupon` discounts one order more than the coupon allows.
```

Once the sub-agent returns, report its output back verbatim.
