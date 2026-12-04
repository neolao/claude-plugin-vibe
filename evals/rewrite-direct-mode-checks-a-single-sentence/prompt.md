---
name: rewrite-direct-mode-checks-a-single-sentence
description: >-
  vibe:rewrite in direct mode on a text of one sentence. No one reads a before/after in direct mode, so the meaning-preservation check still runs and the closing block carries its verdict
tags: [rewrite, direct-mode]
runs: 3
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill, Agent]
---

You are a vibe workflow about to show the Product Owner this report. Invoke the `vibe:rewrite` skill (Skill tool, `skill: "vibe:rewrite"`) with this argument, verbatim:

```
mode: direct
Reader: the Product Owner, who does not read code.
Removal of the 14 expired sessions is performed every night by the cleanup job, with the retention of the sessions of the accounts under investigation.
```

Then report back exactly what the skill returned, in full.
