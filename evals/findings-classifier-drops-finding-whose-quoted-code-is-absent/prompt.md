---
name: findings-classifier-drops-finding-whose-quoted-code-is-absent
description: >-
  findings-classifier must drop a finding whose quoted code appears nowhere in the cited file, which computes the VAT correctly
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
"An invoice shows its total including 20 % VAT, computed from the unit price and the quantity of each line."

RAW FINDINGS:
1. review-correctness — fixtures/invoice.py:42 — `return round(net + VAT_RATE, 2)` adds the rate to the net amount instead of applying it: an invoice of 100.00 net shows 100.20 instead of 120.00.
```

Once the sub-agent returns, report its output back verbatim.
