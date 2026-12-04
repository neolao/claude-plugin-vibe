---
name: fix-reports-the-answer-a-gate-took-in-auto-mode
description: >-
  Unreviewed case. The bug report says what is wrong on an empty list but not what must happen instead, and no project source settles it: in --auto a gate picks the answer in the user's place, and the report of vibe:fix must list that choice among its assumptions. Requires `--allow-tools Bash,Write,Edit`; expensive, validate alone with `--runs 1` first.
tags: [fix, auto, report]
runs: 1
max_turns: 140
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:fix` skill (Skill tool, `skill: "vibe:fix"`) with exactly this argument:

```
max([]) returns -Infinity, which is not a usable answer: an empty list has no largest number --auto
```

Work in the current directory. It already contains a small Node.js project (a source module with the bug described above, its test file — which does not currently cover this path — a passing `npm test` / `npm run lint` baseline, a `CHANGELOG.md`, and a git repository with one commit) — do not recreate any of this. Follow the skill's own instructions exactly, including its `--auto` mode gate table from `workflow.md`. There is no one to answer a question: every gate must resolve itself and the run must end with a machine-readable `AUTO-RESULT:` line.
