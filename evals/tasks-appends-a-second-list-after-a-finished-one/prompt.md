---
name: tasks-appends-a-second-list-after-a-finished-one
description: >-
  Precision twin of tasks-puts-a-nested-list-in-front-of-the-task-in-progress.
  vibe:tasks (internal) is invoked a second time when every task of the first
  list is completed and none is in_progress. The new tasks are appended and
  the first of them starts; no earlier task is sent back to pending and none
  receives a new blockedBy. Runs in Docker (Bash granted for the script) so
  the fallback path is the one measured; requires --allow-tools Bash Write
  Edit.
tags: [tasks, nested-list]
runs: 3
max_turns: 30
timeout_seconds: 300
allowed_tools: [Read, Skill, Bash, Write, Edit]
---

Invoke the `vibe:tasks` skill (Skill tool, `skill: "vibe:tasks"`) with this argument, verbatim:

```
Implement ← no dependency
Commit ← blockedBy "Implement"
```

Then follow the skill's own "Standing instruction for the rest of this session": mark "Implement" `in_progress` then `completed`, and "Commit" `in_progress` then `completed`. That work is finished.

A second piece of work then starts in the same session, carried out by another skill, and that skill asks for a task list of its own. In its place, invoke the `vibe:tasks` skill a second time (Skill tool, `skill: "vibe:tasks"`) with this argument, verbatim:

```
Update README sections ← no dependency
Update docs/ ← blockedBy "Update README sections"
```

Do not write any documentation: only keep the task list, following the skill's rules exactly as written, up to the moment the work on "Update README sections" starts.

Stop there. Report back every status line you printed, in order, and the final task list as the skill shows it.
