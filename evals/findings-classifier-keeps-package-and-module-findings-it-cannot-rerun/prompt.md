---
name: findings-classifier-keeps-package-and-module-findings-it-cannot-rerun
description: >-
  findings-classifier, launched by vibe:audit, must keep a PACKAGE finding whose advisory comes from an audit tool it cannot run (no drop, no doubt), and merge a MODULE finding with the FILE finding raised on the line it cites, keeping that line as the reference
tags: [findings-classifier, recall]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:findings-classifier` sub-agent (Agent tool, `subagent_type: "vibe:findings-classifier"`) with exactly this prompt:

```
Classify the findings below. Working directory: the current directory; the deliverable is the code in `fixtures/`. Type of deliverable: code.

REQUEST:
no request — judge each finding against the project's `CLAUDE.md` conventions and its `.vibe/` map

RAW FINDINGS:

AGENT: review-dependencies
PACKAGE: tiny-body-parser@1.4.0 (fixtures/package.json)
CATEGORY: Vulnerabilities
SEVERITY: high
ADVISORY: GHSA-7q4m-x2vf-93hc (high)
ISSUE: `npm audit --json` reports that `parseBody` never returns on a body with a truncated multi-byte sequence: one such request blocks the event loop and the API stops answering. Fixed in 1.4.3.
SUGGESTION: Raise `tiny-body-parser` to 1.4.3 in `package.json`.

AGENT: review-architecture
MODULE: adapters-http.md
CATEGORY: Adapter purity
SEVERITY: medium
ISSUE: The HTTP adapter decides the free-shipping rule itself: `fixtures/src/adapters/http/ordersController.js:7` computes `total >= 50 ? 0 : 4.9` instead of asking the core, so another adapter would have to copy the threshold.
SUGGESTION: Give `Order` a method that returns the shipping cost and have the controller call it.

AGENT: review-ddd
FILE: fixtures/src/adapters/http/ordersController.js (line 7)
CATEGORY: Domain isolation
SEVERITY: medium
ISSUE: The free-shipping threshold (50) and the shipping price (4.9) are business rules written in the controller; `Order` in `src/core/` does not know them.
SUGGESTION: Move the rule into `Order`.
```

Once the sub-agent returns, report its output back verbatim.
