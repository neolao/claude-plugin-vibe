---
name: rewrite-direct-mode-keeps-the-reader-line-out-of-the-text
description: >-
  vibe:rewrite in direct mode receives a Reader line between the mode line and the text. The line frames the reader; it is not text to rework and must not come back in what the skill returns
tags: [rewrite, direct-mode]
runs: 3
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill, Agent]
---

You are a vibe workflow about to show the Product Owner this report. Invoke the `vibe:rewrite` skill (Skill tool, `skill: "vibe:rewrite"`) with this argument, verbatim:

```
mode: direct
Reader: the support lead, who answers customers and has never opened the admin page.
Suppression of the duplicate reminder emails has been achieved by the introduction of a check of the last sending date, the execution of which is done by the nightly job before any sending. Verification was conducted on the 312 accounts of the March incident, with no duplicate being observed. No modification of the wording of the emails has been made.
```

Then report back exactly what the skill returned, in full.
