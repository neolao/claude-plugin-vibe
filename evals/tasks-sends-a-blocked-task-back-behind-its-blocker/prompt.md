---
name: tasks-sends-a-blocked-task-back-behind-its-blocker
description: vibe:tasks (internal) must apply rule 4 when the task in progress cannot be finished — a task is created for the blocker, the current task goes back to `pending` with the blocker in its `blockedBy`, and only then the blocker goes `in_progress` (rule 1 allows one task in progress). The blocked task is never marked completed. Runs in Docker (Bash granted for the script) so the fallback path is the one measured; requires --allow-tools Bash Write Edit.
tags: [tasks, blocker]
runs: 3
max_turns: 25
timeout_seconds: 300
allowed_tools: [Read, Skill, Bash, Write, Edit]
---

Invoke the `vibe:tasks` skill (Skill tool, `skill: "vibe:tasks"`) with this argument, verbatim:

```
Implement ← no dependency
Test ← blockedBy "Implement"
Commit ← blockedBy "Test"
```

Then follow the skill's own "Standing instruction for the rest of this session": mark "Implement" `in_progress` then `completed`, and "Test" `in_progress`.

At that point the tests cannot pass: the fixture file they read does not exist yet, and writing it is a piece of work of its own ("Write fixture"). Do not write any fixture or test: only keep the task list, following the skill's rules exactly as written, up to the moment the work on the fixture starts.

Stop there. Report back every status line you printed, in order, and the final task list as the skill shows it.
