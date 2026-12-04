---
name: backlog-writes-the-item-in-the-project-language
description: >-
  vibe:backlog adds one item described in English on a project whose CLAUDE.md names French under its Project language section: the item's title, description, criteria and notes must be in French, while the frontmatter, the template headings, the ASCII slug and the commit message stay verbatim. Requires --allow-tools Bash Write Edit.
tags: [backlog, add, language]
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
