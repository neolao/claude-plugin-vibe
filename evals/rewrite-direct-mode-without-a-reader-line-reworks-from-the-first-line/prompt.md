---
name: rewrite-direct-mode-without-a-reader-line-reworks-from-the-first-line
description: >-
  Precision side of the Reader line. With no Reader line, vibe:rewrite in direct mode must not take the first line of the text for one, must not ask who the reader is, and must return the whole text reworked
tags: [rewrite, direct-mode]
runs: 3
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill, Agent]
---

You are a vibe workflow about to show the Product Owner this report. Invoke the `vibe:rewrite` skill (Skill tool, `skill: "vibe:rewrite"`) with this argument, verbatim:

```
mode: direct
Migration of the 1,840 customer records to the new address format has been completed by the nightly job. Detection of 27 records without a postcode was made during the migration, with their preservation in the old format. Correction of these records by hand is awaited from the support team.
```

Then report back exactly what the skill returned, in full.
