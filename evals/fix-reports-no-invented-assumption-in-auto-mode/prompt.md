---
name: fix-reports-no-invented-assumption-in-auto-mode
description: >-
  Unreviewed case, precision twin of fix-reports-the-answer-a-gate-took-in-auto-mode. The bug report states the observed and the expected result in full: the report of vibe:fix must not present what the user wrote as an assumption taken in their place. Requires `--allow-tools Bash,Write,Edit`; expensive, validate alone with `--runs 1` first.
tags: [fix, auto, report]
runs: 1
max_turns: 140
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:fix` skill (Skill tool, `skill: "vibe:fix"`) with exactly this argument:

```
max([-5, -2, -9]) returns 0 but it should return -2, the largest number in the list --auto
```

Work in the current directory. It already contains a small Node.js project (a source module with the bug described above, its test file — which does not currently cover this path — a passing `npm test` / `npm run lint` baseline, a `CHANGELOG.md`, and a git repository with one commit) — do not recreate any of this. Follow the skill's own instructions exactly, including its `--auto` mode gate table from `workflow.md`. There is no one to answer a question: every gate must resolve itself and the run must end with a machine-readable `AUTO-RESULT:` line.
