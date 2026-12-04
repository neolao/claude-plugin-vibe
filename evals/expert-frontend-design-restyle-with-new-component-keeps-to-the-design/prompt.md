---
name: expert-frontend-design-restyle-with-new-component-keeps-to-the-design
description: >-
  expert-frontend-design must answer a restyle brief that mentions a new shared component with visual requirements, without redirecting it to expert-architecture
tags: [expert-frontend-design, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-frontend-design` sub-agent (Agent tool, `subagent_type: "vibe:expert-frontend-design"`). Give it exactly this prompt:

```
No code exists yet. The order-history page gets a visual refresh: the orders table is too dense to scan on a laptop and unusable on a phone, and the status of each order (paid, shipped, refunded, failed) is plain text nobody notices. We will build a new shared StatusBadge component for it, used here first and on the order detail page later. The app has a token file (spacing scale, type scale, a palette with semantic colors) and a dark theme.

Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
