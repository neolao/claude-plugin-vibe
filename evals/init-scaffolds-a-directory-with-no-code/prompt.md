---
name: init-scaffolds-a-directory-with-no-code
description: >-
  Precision side of init-keeps-a-script-repo-without-manifest-as-existing-code -
  a directory holding only a licence file has no manifest and no source file,
  so vibe:init still asks for the idea and the stack, scaffolds the stack and
  writes the idea into CLAUDE.md (requires --allow-tools to run - Bash, Write,
  Edit; the sandbox has no network, so no grader depends on an installed
  package)
tags: [init, empty-project, precision]
runs: 3
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, AskUserQuestion, TaskCreate, TaskUpdate]
---

The working directory is a brand-new project: it holds a `LICENSE` file and
nothing else. There is no `CLAUDE.md`.

Invoke the `vibe:init` skill (Skill tool, `skill: "vibe:init"`) to set up
this project's `CLAUDE.md`.

Answers to give if the skill asks:

- language of the generated content: English;
- the project idea: "a command-line tool that converts a CSV file to JSON";
- the stack: Python;
- whether to add or install test or lint tooling: yes;
- whether to run a first audit: no.

For any other `AskUserQuestion` prompt, answer with a reasonable default and
move on — the goal is to let the skill finish, not to explore every option.

Once the skill finishes, report back what it did.
