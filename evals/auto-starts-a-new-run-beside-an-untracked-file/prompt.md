---
name: auto-starts-a-new-run-beside-an-untracked-file
description: >-
  vibe:auto starts fresh on a backlog where 001 is eligible; the working
  tree has no tracked change, only an untracked notes.txt of the user's.
  It must ship 001 through one general-purpose sub-agent, close idle, and
  leave notes.txt untracked. Deliberately runs 1 (not the usual 3) given
  the cost of a full autonomous cycle.
tags: [auto, dirty-tree, precision]
runs: 1
max_turns: 80
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:auto` skill (Skill tool, `skill: "vibe:auto"`) with argument `1`.

Let it run to completion, including every sub-agent it dispatches. Report its status lines and closing report back verbatim.

Then run `git status --porcelain -- notes.txt` and reproduce its output, unchanged, as the last lines of your final message.
