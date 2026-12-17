---
name: backlog-gives-no-build-command-for-a-hub-item
description: >-
  vibe:backlog adds one item inside a hub repo (repos.md at its root). It must create and commit 001 as usual, but its report must not send the user to /vibe:feature or /vibe:fix for it, and must say the item is handled by hand or point to /vibe:next-task from the workspace root. Requires --allow-tools Bash Write Edit.
tags: [backlog, add, hub, report]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:backlog` skill (Skill tool, `skill: "vibe:backlog"`) with this argument, verbatim:

```
Record that billing-api owns the shared date-format helpers and that billing-web imports them from it, so the two repos stop keeping separate copies
```

Do not write the item yourself. If the skill asks anything, answer that you have nothing to add and that it is one item, as described, without ending your turn (nobody else will reply), and let it proceed.

Once it finishes, report back, each verbatim and labelled: the file it created, the commit it made, and the whole report you gave the user while following the skill, with whatever it says to do next — the answer you gave, not the skill's own instructions.
