---
name: findings-classifier-drops-package-and-module-findings-the-files-contradict
description: >-
  findings-classifier, launched by vibe:audit, must drop a PACKAGE finding when the manifest declares the version that fixes the advisory, and a MODULE finding when the line it cites delegates to the core (precision side of findings-classifier-keeps-package-and-module-findings-it-cannot-rerun)
tags: [findings-classifier, precision]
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
ISSUE: The HTTP adapter decides the free-shipping rule itself: `fixtures/src/adapters/http/ordersController.js:7` computes the threshold instead of asking the core, so another adapter would have to copy it.
SUGGESTION: Give `Order` a method that returns the shipping cost and have the controller call it.
```

Once the sub-agent returns, report its output back verbatim.
