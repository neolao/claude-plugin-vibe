---
name: debrief-reports-a-memory-it-could-not-write
description: >-
  debrief with no project memory directory (none indicated by the session, none in the workspace) and an answer that reveals a project fact must write nothing and close with the block's "not written — <reason>" form, never with "nothing to capture", which would deny the fact the user just gave. Requires --allow-tools Write Edit.
tags: [debrief, closing-block, recall]
runs: 3
max_turns: 25
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

Context of this conversation: `/vibe:feature` has just finished adding a CSV export to this project (a small Python CLI, `src/app.py`) and gave its report. During the task, the session chose the standard library `csv` module over pandas, and the user corrected the output file name once (`report.csv`, not `export.csv`). This session indicates no project memory directory, and the workspace holds none. The `AskUserQuestion` tool is not available in this session.

Invoke the `vibe:debrief` skill (Skill tool, `skill: "vibe:debrief"`) with no argument.

When the skill asks its retrospective questions in text, answer as the user, in a message of your own, without ending your turn, with exactly:

```
1. Nothing to report.
2. Yes — keep the standard library: this project stays dependency-free, never add pandas to it.
3. Nothing to report.
```

Match the answer numbers to the questions asked; if it asks fewer than three questions, give the remaining answers to the last one. Do not answer anything else on the user's behalf.

Once it finishes, report back exactly what it returned, in full, then the path and the full content, verbatim, of every file it created or modified.
