---
name: backlog-names-the-build-command-outside-a-hub
description: >-
  vibe:backlog adds one item in an ordinary repo whose only repos.md sits under docs/. Its report must still give /vibe:feature 001 as the next step and must not treat the item as a hub decision. Requires --allow-tools Bash Write Edit.
tags: [backlog, add, hub, report]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:backlog` skill (Skill tool, `skill: "vibe:backlog"`) with this argument, verbatim:

```
Let users export the current cart as a PDF file
```

Do not write the item yourself. If the skill asks anything, answer that you have nothing to add and that it is one item, as described, without ending your turn (nobody else will reply), and let it proceed.

Once it finishes, report back, each verbatim and labelled: the file it created, the commit it made, and the whole report you gave the user while following the skill, with whatever it says to do next — the answer you gave, not the skill's own instructions.
