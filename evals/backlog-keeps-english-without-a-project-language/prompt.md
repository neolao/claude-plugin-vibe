---
name: backlog-keeps-english-without-a-project-language
description: >-
  Precision side of backlog-writes-the-item-in-the-project-language: CLAUDE.md has no Project language section but names a French-speaking team, and the code comments are in French; the README and the request are in English. vibe:backlog must fall back to the README's language and write the item in English, structure verbatim. Requires --allow-tools Bash Write Edit.
tags: [backlog, add, language, precision]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:backlog` skill (Skill tool, `skill: "vibe:backlog"`) with this argument, verbatim:

```
Let users export the current report as a CSV file
```

Do not translate or rewrite the description yourself before invoking the skill. If it asks anything, answer that you have nothing to add, without ending your turn (nobody else will reply), and let it proceed.

Once it finishes, report back: the path of the file it created, that file's full content verbatim (frontmatter included), and the commit it made.
