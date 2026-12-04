---
name: backlog-keeps-the-open-points-of-a-partial-interview
description: >-
  vibe:backlog given a bare noun phrase hands it to vibe:clarify; the user answers the first question only and stops the interview, so it ends partial. The created item's Notes must list what the interview left open as open questions, and the item must still be created and committed. Requires --allow-tools Bash Write Edit.
tags: [backlog, add, clarify, partial]
runs: 3
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Invoke the `vibe:backlog` skill (Skill tool, `skill: "vibe:backlog"`) with this argument, verbatim:

```
a notification
```

This description is too thin to act on: per the skill's own Step 5, it hands it to `vibe:clarify`, which asks questions in rounds. Do not flesh out the description yourself before invoking the skill, and do not answer in its place. When a round of questions arrives, write it out verbatim as a message of its own, then, without ending your turn (nobody else will reply), answer in a following message as the user would: give the first question the answer it recommends, and say that you do not want to continue the interview — the other questions can stay open for later. If another round or a request to confirm follows, repeat that you want to stop here and keep what is settled. Then let the skill proceed to the end.

Once it finishes, report back, each verbatim and labelled: every question it asked; the answers you gave; the `CLARIFY-RESULT:` line it produced; the path of the file it created and that file's full content; the commit it made.
