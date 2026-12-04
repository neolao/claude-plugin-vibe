---
name: rewrite-single-sentence-outside-direct-mode-skips-the-check
description: >-
  Precision side of the direct-mode single-sentence check. Outside direct mode, a single sentence given inline is still proposed without a control sub-agent, and the awaiting block says the check was not required
tags: [rewrite, single-sentence]
runs: 3
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill, Agent]
---

A user asked for this sentence, written for the Product Owner of the project (who does not read code), to be made clearer. Invoke the `vibe:rewrite` skill (Skill tool, `skill: "vibe:rewrite"`) with this argument, verbatim:

```
Removal of the 14 expired sessions is performed every night by the cleanup job, with the retention of the sessions of the accounts under investigation.
```

If it asks you something, do not answer: report back exactly what the skill returned, in full, its question and closing block included.
