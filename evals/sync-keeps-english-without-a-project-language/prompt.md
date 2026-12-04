---
name: sync-keeps-english-without-a-project-language
description: >-
  Precision side of sync-writes-in-the-project-language: CLAUDE.md has no Project language section but names a French-speaking team, and the code comments are in French; the README is in English. vibe:sync in full mode must fall back to the README's language — index.md, the module docs and the glossary in English, banner verbatim. Requires --allow-tools Bash,Write,Edit.
tags: [sync, full, language, precision]
runs: 3
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments, on the project in this workspace. There is no `.vibe/` directory yet.

Once it finishes, report in short plain sentences which files it created.
