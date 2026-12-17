---
name: backlog-keeps-the-title-and-every-location-of-a-handed-over-entry
description: >-
  vibe:backlog given one entry that opens with its own title, then a cause, three path:line locations, a test name and a fix direction. The item's heading must be that title word for word, and the item must carry all three locations and the test name verbatim. Requires --allow-tools Bash Write Edit.
tags: [backlog, add, entry, references]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:backlog` skill (Skill tool, `skill: "vibe:backlog"`) with this argument, verbatim, on a single line:

```
Round money once, at the invoice total — amounts are rounded at each line and again at the total, so an invoice can drift by a cent from the sum of its lines: billing/lines.py:14, billing/totals.py:31, billing/export.py:21; tests/test_totals.py::test_total_matches_sum_of_lines covers it; fix direction: keep full precision per line and round once, at the total.
```

Do not write the item yourself, and do not reword the argument before invoking the skill. If the skill asks anything, answer that you have nothing to add and that it is one item, as described, without ending your turn (nobody else will reply), and let it proceed.

Once it finishes, report back, each labelled: the path of the file it created, that file's full content verbatim, and the commit it made. Do not quote the argument above in your report.
