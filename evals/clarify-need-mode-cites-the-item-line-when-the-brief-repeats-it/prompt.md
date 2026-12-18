---
name: clarify-need-mode-cites-the-item-line-when-the-brief-repeats-it
description: >-
  Precision twin of
  clarify-need-mode-cites-the-brief-sentence-and-the-memory-file. The
  brief only repeats what the backlog item file already states (who
  receives the digest, when it is sent). clarify in `mode: need` must
  cite the item's line for those decisions and give no decision the
  brief as its source, since a file states each fact. Needs
  --allow-tools AskUserQuestion to run.
tags: [clarify, need-mode, precision]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Agent, AskUserQuestion]
---

You are the build workflow of `vibe:feature`, framing the need before any plan. Invoke the `vibe:clarify` skill (Skill tool, `skill: "vibe:clarify"`) with this argument, verbatim:

```
mode: need
Backlog item 009 — Weekly digest email (the item file is .vibe/backlog/009-weekly-digest-email.md in the current directory). Team leads get a digest of their team's week by email, every Monday at 08:00.
```

The current directory holds the project's `.vibe/` (index, backlog). No project memory directory is indicated for this session.

When `vibe:clarify` asks a round of questions (through `AskUserQuestion`, or as text in its `❓ **Q1**` / `➡️` format), do not wait for a separate message — answer every question yourself, right away, decisively, as the Product Owner would (for example: a week with no activity sends no email). If a later round asks anything further, answer it the same way until `vibe:clarify` reaches its end state.

In your final message, reproduce `vibe:clarify`'s entire run verbatim: every round of questions it asked, the answers you gave, and its closing report (the `CLARIFY-RESULT:` line and everything under it).
