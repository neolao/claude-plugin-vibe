---
name: expert-cli-dx-names-no-expert-when-none-covers-the-brief
description: >-
  Precision twin of the expert-data redirect: expert-cli-dx given a brief no
  expert of the plugin covers (which licence to publish a tool under, and who
  signs the contributor agreement) must say so in one line, instead of naming
  the nearest expert or inventing an identifier a caller would then try to
  launch
tags: [expert-cli-dx, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-cli-dx` sub-agent (Agent tool, `subagent_type: "vibe:expert-cli-dx"`) with this brief plus the consultation request below.

Brief:

```
We are about to publish our internal `stockctl` tool as open source and need
to decide which licence it goes out under (permissive or copyleft), whether
outside contributors must sign a contributor agreement, and who in the company
signs off on both. There is no code change: no command, flag or output of the
tool is touched, and the repository stays where it is.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
