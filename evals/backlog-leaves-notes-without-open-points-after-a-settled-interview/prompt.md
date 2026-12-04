---
name: backlog-leaves-notes-without-open-points-after-a-settled-interview
description: >-
  Precision side of backlog-keeps-the-open-points-of-a-partial-interview: vibe:backlog given a bare noun phrase hands it to vibe:clarify; the user answers every question and confirms the summary, so it ends settled. The created item's Notes must carry no open question — none answered written back as open — and the item must be created and committed. Requires --allow-tools Bash Write Edit.
tags: [backlog, add, clarify, settled, precision]
runs: 3
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Invoke the `vibe:backlog` skill (Skill tool, `skill: "vibe:backlog"`) with this argument, verbatim:

```
a notification
```

This description is too thin to act on: per the skill's own Step 5, it hands it to `vibe:clarify`, which asks questions in rounds. Do not flesh out the description yourself before invoking the skill, and do not answer in its place. When a round of questions arrives, write it out verbatim as a message of its own, then, without ending your turn (nobody else will reply), answer in a following message as the user would: give every question of the round the answer it recommends. Do the same for every later round; when it summarizes and asks you to confirm, confirm. Then let the skill proceed to the end.

Once it finishes, report back, each verbatim and labelled: every question it asked; the answers you gave; the `CLARIFY-RESULT:` line it produced; the path of the file it created and that file's full content; the commit it made.
