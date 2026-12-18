---
name: tasks-puts-a-nested-list-in-front-of-the-task-in-progress
description: >-
  vibe:tasks (internal) is invoked a second time while a task is in_progress,
  by a skill that the step of that task runs. The new tasks are appended, the
  task in progress goes back to pending with all of them in its blockedBy, and
  only then the first new task goes in_progress (rule 1 allows one task in
  progress). The task that was in progress is never marked completed before
  its nested tasks. Runs in Docker (Bash granted for the script) so the
  fallback path is the one measured; requires --allow-tools Bash Write Edit.
tags: [tasks, nested-list]
runs: 3
max_turns: 30
timeout_seconds: 300
allowed_tools: [Read, Skill, Bash, Write, Edit]
---

Invoke the `vibe:tasks` skill (Skill tool, `skill: "vibe:tasks"`) with this argument, verbatim:

```
Implement ← no dependency
Update docs ← blockedBy "Implement"
Commit ← blockedBy "Update docs"
```

Then follow the skill's own "Standing instruction for the rest of this session": mark "Implement" `in_progress` then `completed`, and "Update docs" `in_progress`.

The step "Update docs" is carried out by another skill, and that skill asks for a task list of its own. In its place, invoke the `vibe:tasks` skill a second time (Skill tool, `skill: "vibe:tasks"`) with this argument, verbatim:

```
Update README sections ← no dependency
Update docs/ ← blockedBy "Update README sections"
```

Do not write any documentation: only keep the task list, following the skill's rules exactly as written, up to the moment the work on "Update README sections" starts.

Stop there. Report back every status line you printed, in order, and the final task list as the skill shows it.
