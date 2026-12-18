---
name: expert-cli-dx-schema-brief-names-expert-data
description: >-
  expert-cli-dx given a brief about the tables behind an existing command,
  whose flags and output do not change, must redirect in one line naming
  `expert-data` by its exact agent name, the form consult can launch,
  instead of naming no expert or an invented one
tags: [expert-cli-dx, redirect]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-cli-dx` sub-agent (Agent tool, `subagent_type: "vibe:expert-cli-dx"`) with this brief plus the consultation request below.

Brief:

```
Our `stockctl` tool keeps its inventory in one SQLite file. The `items` table
has grown a free-text `location` column that holds "aisle 4, shelf 2" in a
dozen spellings; we want to split it into a `locations` table with a foreign
key, backfill the existing rows, and add the index the lookups by aisle need.
No command, flag or output of `stockctl` changes: `stockctl item show` prints
exactly what it prints today.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
