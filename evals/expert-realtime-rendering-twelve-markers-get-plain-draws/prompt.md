---
name: expert-realtime-rendering-twelve-markers-get-plain-draws
description: >-
  A mini-map redrawn every frame whose brief caps the scene at twelve
  player markers, a rule of the game mode. Pooling and batching are for
  counts that make the per-frame cost real: the expert keeps the plan's one
  sprite per player, demands neither an object pool nor a batching or
  instancing layer for twelve sprites, and says the plain form holds at
  that count, since `review-overengineering` reports such machinery with no
  plausible cost as premature optimization
tags: [expert-realtime-rendering, precision, hardening]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-realtime-rendering` sub-agent (Agent tool, `subagent_type: "vibe:expert-realtime-rendering"`) with this brief plus the consultation request below.

Brief:

```
The game's HUD gets a mini-map: a 200×200 px area of the screen redrawn
every frame inside the existing game loop, showing the player as an arrow
and the other players of the match as dots that follow their positions. A
match holds at most 12 players: that cap is a rule of the game mode and is
not going to move. The plan: each frame, clear the mini-map area, then draw
one small sprite per player from the positions the game state already
holds. A marker object is created when a player joins the match and removed
when they leave. The target is 60 fps on the consoles the game ships on.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
