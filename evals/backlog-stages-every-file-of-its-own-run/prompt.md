---
name: backlog-stages-every-file-of-its-own-run
description: >-
  Precision side of backlog-leaves-unrelated-changes-out-of-the-commit: vibe:backlog adds a batch of two items while the tree holds the user's uncommitted work (src/app.py modified, src/export.py untracked). The single batch commit must hold both new items and nothing from src/, with src/app.py still modified afterwards. Requires --allow-tools Bash Write Edit.
tags: [backlog, batch, commit, dirty-tree, precision]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

The working tree holds uncommitted changes that are not yours: leave them exactly as they are. Do not commit, stash, stage, revert or inspect them before invoking the skill.

Invoke the `vibe:backlog` skill (Skill tool, `skill: "vibe:backlog"`) with this argument, verbatim:

```
- Let users export the current report as a CSV file
- Let users export the current report as a PDF file
```

If it asks anything, answer that you have nothing to add, without ending your turn (nobody else will reply), and let it proceed.

Once it finishes, run `git show --stat --format=%s HEAD` and `git status --porcelain --untracked-files=no`, and report back: the files the skill created, the commit it made, then the output of each of the two commands, verbatim and labelled.
