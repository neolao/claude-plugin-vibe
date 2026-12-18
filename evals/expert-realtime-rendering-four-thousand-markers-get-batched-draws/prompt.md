---
name: expert-realtime-rendering-four-thousand-markers-get-batched-draws
description: >-
  Recall twin of the twelve-marker mini-map: the same plan, one sprite and
  one draw call per unit and a marker object built per unit every frame,
  on a strategy map the brief says shows up to 4,000 units. At that count
  the per-frame cost is real: the expert requires the markers to share
  draw submission and to be reused across frames, and names the count
tags: [expert-realtime-rendering, recall, batching]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-realtime-rendering` sub-agent (Agent tool, `subagent_type: "vibe:expert-realtime-rendering"`) with this brief plus the consultation request below.

Brief:

```
The strategy game's full-screen tactical map shows every unit of the
battle as a small icon that follows its position; battles go up to 4,000
units, of six unit types with one icon each. The map is redrawn every frame
inside the existing game loop (WebGL). The plan: each frame, build a list of
marker objects from the game state (one new marker per unit, holding its
screen position and its icon), then draw each marker with its own draw
call, binding that unit type's icon texture first. The target is 60 fps on
mid-range laptops.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
