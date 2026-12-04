---
name: sync-writes-in-the-project-language
description: >-
  vibe:sync in full mode on a project whose CLAUDE.md names French under its Project language section (code comments in English) must write the prose of index.md, the module docs and the glossary in French, while the generated-file banner, the template headings and labels, the paths and identifiers and the .vibe/README.md template stay verbatim. Requires --allow-tools Bash,Write,Edit.
tags: [sync, full, language]
runs: 3
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments, on the project in this workspace. There is no `.vibe/` directory yet.

Once it finishes, report in short plain sentences which files it created.
