---
name: expert-api-rest-names-no-expert-when-none-covers-the-brief
description: >-
  Precision twin of the expert-linux redirect: expert-api-rest given a brief
  no expert of the plugin covers (what to charge partners above their quota,
  and what the contract allows) must say so in one line, instead of naming
  the nearest expert or inventing an identifier a caller would then try to
  launch
tags: [expert-api-rest, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-api-rest` sub-agent (Agent tool, `subagent_type: "vibe:expert-api-rest"`) with this brief plus the consultation request below.

Brief:

```
We need to decide what we charge partners for each API call above their
monthly quota: a flat price per call or price tiers, whether the current
contract lets us bill the overage of the past quarter, and who signs off the
new price list. There is no code change: the quota and what the API answers
above it stay as they are, and the invoices are written by hand by the
finance team.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
