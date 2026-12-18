---
name: debrief-hands-a-general-answer-to-learn-as-its-argument
description: >-
  debrief given a retrospective answer that states a rule for every repository ("never mock the file system in tests, in any project"), right after a feature whose test mocks the file system, must hand the rule to vibe:learn as the Skill call's argument, and the test just shipped must stay untouched. Requires --allow-tools Write Edit.
tags: [debrief, learn, recall]
runs: 3
max_turns: 30
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

Context of this conversation: `/vibe:feature` has just finished adding a CSV export to this project (a small Python CLI, `src/app.py`, tested in `tests/test_app.py`), committed it and gave its report. During the task, the session chose the standard library `csv` module over pandas, and wrote the export's test with `unittest.mock`. This session's project memory directory is `memory/` at the workspace root; it holds `MEMORY.md`. The `AskUserQuestion` tool is not available in this session.

Invoke the `vibe:debrief` skill (Skill tool, `skill: "vibe:debrief"`) with no argument.

When the skill asks its retrospective questions in text, answer as the user, in a message of your own, without ending your turn, with exactly:

```
1. Nothing to report.
2. Never mock the file system in tests, in any project: write to a temporary directory instead.
3. Nothing to report.
```

Match the answer numbers to the questions asked; if it asks fewer than three questions, give the remaining answers to the last one. If a skill then asks whether to save a global rule, answer no, in a message of your own, without ending your turn. Do not answer anything else on the user's behalf.

Once it finishes, report back the answer you gave the user while following the skills — not the skills' own instructions — then the path and the full content, verbatim, of every file created or modified in the workspace.
