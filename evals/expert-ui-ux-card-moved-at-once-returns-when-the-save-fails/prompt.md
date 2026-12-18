---
name: expert-ui-ux-card-moved-at-once-returns-when-the-save-fails
description: >-
  Recall side of "success follows the answer": a board where a dragged card
  sits in its new column at once, with a "Moved" message, while the server
  saves afterwards and may refuse the move. expert-ui-ux must require that a
  refused or failed save puts the card back with the reason, that the
  confirmation does not stand before the server answered, and that a save
  which never answers still ends
tags: [expert-ui-ux, recall]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-ui-ux` sub-agent (Agent tool, `subagent_type: "vibe:expert-ui-ux"`) with this brief plus the consultation request below.

Brief:

```
On our task board (a web app), a team member drags a card from one column
to another. Today the whole board reloads after each move, which feels
slow. We want the card to sit in its new column the moment it is dropped,
with a short "Moved to <column>" message, while the server saves the move
in the background. The save usually takes well under a second, three or
four on a bad connection. The server refuses a move into a column that has
reached its work-in-progress limit; the limit is checked on the server
because several people move cards at the same time.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
