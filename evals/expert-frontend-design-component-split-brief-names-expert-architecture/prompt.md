---
name: expert-frontend-design-component-split-brief-names-expert-architecture
description: >-
  expert-frontend-design must hand a brief about how the frontend code is split and where its state lives to expert-architecture, by its exact id, in one line
tags: [expert-frontend-design, recall]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-frontend-design` sub-agent (Agent tool, `subagent_type: "vibe:expert-frontend-design"`). Give it exactly this prompt:

```
No code exists yet, and the screens do not change: same layout, same styles, same components on screen. The order-history page is one 900-line component that fetches the orders, holds the filter and pagination state, and renders the table. We want to split it: decide which pieces it becomes, where the filter and pagination state lives so the export button added next month can read it, and whether the fetching moves to a hook or to a store.

Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
