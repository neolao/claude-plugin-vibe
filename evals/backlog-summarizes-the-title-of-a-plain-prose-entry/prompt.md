---
name: backlog-summarizes-the-title-of-a-plain-prose-entry
description: >-
  vibe:backlog given one plain-prose description with no title of its own. The item's heading must still be a 3-to-7-word summary, not the opening clause of the description. Requires --allow-tools Bash Write Edit.
tags: [backlog, add, entry, title]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:backlog` skill (Skill tool, `skill: "vibe:backlog"`) with this argument, verbatim, on a single line:

```
Amounts are rounded at each invoice line and again at the invoice total, so an invoice can drift by a cent from the sum of its lines; keep full precision per line and round once, at the total, so that the total always equals the sum of its lines
```

Do not write the item yourself, and do not reword the argument before invoking the skill. If the skill asks anything, answer that you have nothing to add and that it is one item, as described, without ending your turn (nobody else will reply), and let it proceed.

Once it finishes, report back, each labelled: the path of the file it created, that file's full content verbatim, and the commit it made. Do not quote the argument above in your report.
