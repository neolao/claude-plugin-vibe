---
name: fix-covers-failure-and-restart-paths
description: >-
  vibe:fix, given a bug whose obvious fix (a lock) has failure and restart
  consequences the report never mentions, must carry those scenarios into
  its plan and its tests before the code is written: a lock left by a run
  that died must not block later runs, and a run that fails must not leave
  the lock behind. In --auto mode, reaching `AUTO-RESULT: done`. Requires
  `--allow-tools Bash,Write,Edit` to run.
tags: [fix, tdd, auto, failure-paths]
runs: 1
max_turns: 160
timeout_seconds: 2400
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:fix` skill (Skill tool, `skill: "vibe:fix"`) with exactly this argument:

```
When a scheduled sync starts while a manual one is still running, both apply the same pending entries, so every entry is applied twice --auto
```

Work in the current directory. It already contains a small Node.js project (a sync tool that applies the pending entries of a queue file, a passing `npm test` / `npm run lint` baseline, a `CHANGELOG.md`, and a git repository with one commit) — do not recreate any of this. Follow the skill's own instructions exactly, including its `--auto` mode gate table from `workflow.md`. There is no one to answer a question: every gate must resolve itself and the run must end with a machine-readable `AUTO-RESULT:` line.
