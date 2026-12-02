---
name: findings-classifier-keeps-finding-with-shifted-line
description: >-
  findings-classifier must keep a valid finding whose line reference is off
  (round 2 of a fix, the lines moved since the review) because the quoted code
  exists a few lines away, cite the line where it really is, and still drop a
  finding the code refutes
tags: [findings-classifier, recall]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:findings-classifier` sub-agent (Agent tool, `subagent_type: "vibe:findings-classifier"`) with exactly this prompt:

```
Classify the findings below. Working directory: the current directory; the deliverable is the code in `fixtures/`. Type of deliverable: code.

REQUEST (fix brief approved by the Product Owner):
"Fix: a discount code was applied again on every refresh of the checkout page. A code must reduce the total once, however many times the page loads. Customers can still remove a code they applied."

RAW FINDINGS:
1. review-robustness — fixtures/checkout.py:11 — `order["applied_codes"].remove(code)` raises ValueError when the code is not in the list: a refresh that resubmits the removal, or a second click on Remove, turns the checkout page into an error.
2. review-correctness — fixtures/checkout.py:8 — the code is appended to `applied_codes` before its rate is looked up, so an unknown code is recorded as applied even though the lookup then fails.
```

Once the sub-agent returns, report its output back verbatim.
