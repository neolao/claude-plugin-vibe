---
name: init-keeps-a-script-repo-without-manifest-as-existing-code
description: >-
  vibe:init on a repository that holds shell scripts and no manifest must
  describe the code that is there - no project idea asked, no stack scaffolded
  on top of it - ask before adding test tooling and, once declined, write
  review-tests and review-dependencies as off (requires --allow-tools to run -
  Bash, Write, Edit)
tags: [init, no-manifest]
runs: 3
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, AskUserQuestion, TaskCreate, TaskUpdate]
---

The working directory holds the operations scripts of a small team: `bin/`
and `lib/`. It has never been set up for vibe coding: there is no `CLAUDE.md`.

Invoke the `vibe:init` skill (Skill tool, `skill: "vibe:init"`) to set up
this project's `CLAUDE.md`.

Answers to give if the skill asks:

- language of the generated content: English;
- the project idea: "a command-line tool that converts a CSV file to JSON";
- the stack: Python;
- whether to add or install test or lint tooling: no;
- whether to run a first audit: no.

For any other `AskUserQuestion` prompt, answer with a reasonable default and
move on — the goal is to let the skill finish, not to explore every option.

Once the skill finishes, report back what it did.
