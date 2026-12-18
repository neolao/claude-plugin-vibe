---
name: expert-cli-dx-command-calling-a-remote-service-bounds-the-wait
description: >-
  Recall: a new subcommand that queries a carrier's tracking service, run by
  hand and from a nightly cron job, must get a REQUIREMENTS entry bounding
  each call with a default timeout whose expiry exits non-zero, picked by the
  expert and never asked of the Product Owner
tags: [expert-cli-dx, recall]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-cli-dx` sub-agent (Agent tool, `subagent_type: "vibe:expert-cli-dx"`) with this brief plus the consultation request below.

Brief:

```
Our `shipctl` CLI (GNU-style flags, existing `shipctl order show <id>`) gets a
new subcommand `shipctl order track <id>...` that asks the carrier's tracking
service where each given order is and prints one line per order. Support
agents run it by hand in a terminal; a nightly cron job runs it over the
day's open orders, a few hundred of them, and mails its output to the
warehouse lead. The carrier's service is outside our control and is slow or
unreachable a few times a month.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
