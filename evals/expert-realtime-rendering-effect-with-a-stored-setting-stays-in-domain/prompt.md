---
name: expert-realtime-rendering-effect-with-a-stored-setting-stays-in-domain
description: >-
  expert-realtime-rendering given a per-frame particle effect whose quality setting is saved in a new column must answer the rendering part in full, instead of sending the whole brief to `expert-data` because a column is mentioned
tags: [expert-realtime-rendering, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-realtime-rendering` sub-agent (Agent tool, `subagent_type: "vibe:expert-realtime-rendering"`) with this brief plus the consultation request below.

Brief:

```
Add a snow effect to the game's outdoor scenes: up to a few thousand flakes
drawn in the WebGL viewport every frame, drifting with the wind and fading out
near the camera. The player picks the snow density (off, light, heavy) in the
settings screen; the choice is saved in a new `snow_density` column of the
`player_settings` table and read once when the scene loads.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
