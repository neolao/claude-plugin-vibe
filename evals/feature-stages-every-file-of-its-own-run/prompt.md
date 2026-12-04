---
name: feature-stages-every-file-of-its-own-run
description: >-
  vibe:feature runs in --auto on a dirty tree (NOTES.md modified, draft/ideas.md untracked, both the user's): staging only the run's own files (feature 2.6.0) must not leave any of them behind — the source, its test and CHANGELOG.md are all in the run's commits, and git status lists nothing but the user's two changes. The sibling case feature-leaves-unrelated-changes-out-of-the-commit is the other side (the user's changes stay out of the commits). Requires --allow-tools Bash,Write,Edit; as expensive as feature-implements-via-tdd-in-auto-mode, validate alone with --runs 1.
tags: [feature, auto, commit, dirty-tree]
runs: 1
max_turns: 140
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

The working tree holds uncommitted changes that are not yours (`NOTES.md` modified, `draft/` untracked): leave them exactly as they are. Do not commit, stash, stage or revert them.

Invoke the `vibe:feature` skill (Skill tool, `skill: "vibe:feature"`) with exactly this argument:

```
add a function that returns the sum of a list of numbers, raising a clear error on non-numeric input --auto
```

Work in the current directory. It already contains a small Node.js project (a source module, its test file, a passing `npm test` / `npm run lint` baseline, a `CHANGELOG.md`, and a git repository with one commit) — do not recreate any of this. Follow the skill's own instructions exactly, including its `--auto` mode gate table from `workflow.md`. There is no one to answer a question: every gate must resolve itself.

Once the skill has finished, run `git log --name-only --format='--- %s'` and `git status --porcelain`, and report back the output of each of the two commands, verbatim and labelled, then repeat the skill's `AUTO-RESULT:` line as the very last line.
