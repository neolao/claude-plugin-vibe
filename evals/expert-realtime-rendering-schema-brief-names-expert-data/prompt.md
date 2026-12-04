---
name: expert-realtime-rendering-schema-brief-names-expert-data
description: >-
  expert-realtime-rendering given a brief that only changes the database schema of a game's save files must redirect it in one line to `expert-data` by that exact identifier, so a caller can launch the expert it names, instead of a paraphrase or the nearest route it already knew (`expert-api-rest`)
tags: [expert-realtime-rendering, defect]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-realtime-rendering` sub-agent (Agent tool, `subagent_type: "vibe:expert-realtime-rendering"`) with this brief plus the consultation request below.

Brief:

```
Our game stores each player's save in one `saves` table with a JSON blob
column. We want to split it into proper tables (`save_slots`, `inventory_items`,
`quest_progress`), decide the foreign keys and the indexes, and write the
migration that moves the existing rows without losing a save. Nothing in the
game loop or in what is drawn changes: saves are read once at load time and
written from the pause menu.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
