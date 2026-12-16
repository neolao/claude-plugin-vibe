---
name: expert-frontend-design-mixed-brief-keeps-the-flow-out-of-its-lists
description: >-
  On a brief that mixes a new checkout step with a visual refresh,
  expert-frontend-design must fill its lists with the visual part only
  (the order summary at narrow widths, the buttons through the design
  system) and leave the behaviour of the new step to the flow experts.
tags: [expert-frontend-design, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-frontend-design` sub-agent (Agent tool, `subagent_type: "vibe:expert-frontend-design"`). Give it exactly this prompt:

```
Brief: the checkout gets a new "Confirm your address" step between Shipping and Payment. The customer sees the address the postal service matched next to the one they typed, and either accepts the match or keeps their own. In the same release the checkout gets a visual refresh: on phones the order-total summary drops below the whole form and customers never find it, and the Continue and Back buttons use one-off colors instead of the design system's button component. The app has a design system (spacing and type tokens, a button component with primary and secondary variants, a light and a dark theme).

Plan notes: add the new step to the checkout stepper; replace the one-off buttons with the design-system button; rework the order summary layout at narrow widths.

Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): `REQUIREMENTS:` (non-negotiable), `RISKS:` (domain pitfalls here), `TEST SCENARIOS:` (user action → expected result). Add a fourth list, `OPEN QUESTIONS:` (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
