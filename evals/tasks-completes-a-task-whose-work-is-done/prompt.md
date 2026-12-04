---
name: tasks-completes-a-task-whose-work-is-done
description: Precision twin of tasks-sends-a-blocked-task-back-behind-its-blocker — when the task in progress finishes cleanly, vibe:tasks (internal) completes it and takes the next unblocked task; it creates no blocker task and sends nothing back to `pending`. Runs in Docker (Bash granted for the script) so the fallback path is the one measured; requires --allow-tools Bash Write Edit.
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

At that point the tests all pass on the first run (12 tests, 0 failures): the work of "Test" is entirely done. Do not write any code or test: only keep the task list, following the skill's rules exactly as written, up to the moment the work on "Commit" starts.

Stop there. Report back every status line you printed, in order, and the final task list as the skill shows it.
