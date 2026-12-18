---
name: expert-ui-ux-names-no-expert-when-none-covers-the-brief
description: >-
  Last branch of the redirect: expert-ui-ux given a brief no expert of the
  plugin covers (which plan tiers to sell and at what price, and whether
  sales may grant discounts) must say so in one line, instead of naming the
  nearest expert or inventing an identifier that `vibe:consult` would then
  try to launch. The brief speaks of a pricing page and a checkout but
  changes no screen, flow or message
tags: [expert-ui-ux, precision, redirect-roster]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-ui-ux` sub-agent (Agent tool, `subagent_type: "vibe:expert-ui-ux"`) with this brief plus the consultation request below.

Brief:

```
Before next year's budget we need to decide our commercial offer: whether
we keep three plans or go down to two, what the monthly price of each plan
is, whether the yearly commitment gets two months free, and up to what
percentage a sales representative may discount without asking a manager.
The pricing page and the checkout are not touched in this task: they will
be updated in a later one, once these decisions are made. There is no code
change.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
