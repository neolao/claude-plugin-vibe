---
name: findings-classifier-keeps-need-space-with-a-request
description: >-
  findings-classifier, given a real request, must still route to the need space a finding about a rule of the request the deliverable does not know, instead of defaulting to implementation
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
"Customers get free shipping from 50 € of items, taxes included. Orders shipped outside the EU never get free shipping."

RAW FINDINGS:
1. vibe:requirements-reviewer — fixtures/shipping.py:7 — `shipping_cost` returns 0 as soon as the total reaches 50 and never reads the destination: an order shipped outside the EU gets free shipping, the second rule of the brief is absent from the code.
```

Once the sub-agent returns, report its output back verbatim.
