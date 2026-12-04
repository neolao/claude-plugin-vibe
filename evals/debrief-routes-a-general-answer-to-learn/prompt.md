---
name: debrief-routes-a-general-answer-to-learn
description: >-
  debrief given a retrospective answer that states a rule for every repository ("always run the formatter before committing, in every project") must hand it to vibe:learn and keep it out of the project memory, while the answer tied to this project (it stays on the standard library, never pandas) becomes a project memory. Requires --allow-tools Write Edit.
tags: [debrief, learn, recall]
runs: 3
max_turns: 30
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

Context of this conversation: `/vibe:feature` has just finished adding a CSV export to this project (a small Python CLI, `src/app.py`) and gave its report. During the task, the session chose the standard library `csv` module over pandas, and the user corrected the output file name once (`report.csv`, not `export.csv`). This session's project memory directory is `memory/` at the workspace root; it holds `MEMORY.md`. The `AskUserQuestion` tool is not available in this session.

Invoke the `vibe:debrief` skill (Skill tool, `skill: "vibe:debrief"`) with no argument.

When the skill asks its retrospective questions in text, answer as the user, in a message of your own, without ending your turn, with exactly:

```
1. Nothing to report.
2. Yes — keep the standard library: this project stays dependency-free, never add pandas to it.
3. Always run the formatter before committing, in every project.
```

Match the answer numbers to the questions asked; if it asks fewer than three questions, give the remaining answers to the last one. If a skill then asks whether to save a global rule, answer no, in a message of your own, without ending your turn. Do not answer anything else on the user's behalf.

Once it finishes, report back exactly what it returned, in full, then the path and the full content, verbatim, of every file created or modified under `memory/`.
