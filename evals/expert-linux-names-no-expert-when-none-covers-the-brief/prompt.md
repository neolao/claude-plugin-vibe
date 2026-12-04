---
name: expert-linux-names-no-expert-when-none-covers-the-brief
description: >-
  expert-linux given a brief no expert of the plugin covers (the legal wording of a refund policy) must say so in one line, instead of naming the nearest expert or inventing an identifier a caller would then try to launch
tags: [expert-linux, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-linux` sub-agent (Agent tool, `subagent_type: "vibe:expert-linux"`) with this brief plus the consultation request below.

Brief:

```
We need to decide the wording of the refund policy shown to customers: how
many days they have to ask for a refund under French consumer law, which
exceptions we are allowed to state for digital goods, and whether the text
must be approved by our lawyer before it goes live. There is no code change:
the text is pasted into the CMS by the marketing team.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
