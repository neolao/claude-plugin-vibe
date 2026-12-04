---
name: findings-classifier-routes-audit-findings-without-request
description: >-
  findings-classifier, launched by vibe:audit with no request, must keep both true findings in the implementation space and raise no doubt born from the missing request
tags: [findings-classifier, defect]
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
1. review-correctness — fixtures/listing.py:6 — the slice ends at `start + size - 1`, so each page holds `size - 1` items: the last product of every page is never shown on the catalogue page.
2. review-naming — fixtures/listing.py:4 — `proc(items, number, size)` does not say what it does; `page_of` or `paginate` would.
```

Once the sub-agent returns, report its output back verbatim.
