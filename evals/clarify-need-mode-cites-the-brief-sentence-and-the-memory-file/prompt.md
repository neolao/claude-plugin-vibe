---
name: clarify-need-mode-cites-the-brief-sentence-and-the-memory-file
description: >-
  clarify in `mode: need` settles three facts without asking, each from a
  different kind of source — the sending time from the backlog item file,
  the several-leads rule from a project memory entry, and turning the
  digest off from a sentence only the brief holds. Each decision must
  cite a source the caller's check can go back to — the item's path, the
  memory entry's file path (not its title), and for the brief its
  sentence quoted word for word. Needs --allow-tools AskUserQuestion to
  run.
tags: [clarify, need-mode]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Agent, AskUserQuestion]
---

You are the build workflow of `vibe:feature`, framing the need before any plan. Invoke the `vibe:clarify` skill (Skill tool, `skill: "vibe:clarify"`) with this argument, verbatim:

```
mode: need
Backlog item 009 — Weekly digest email (the item file is .vibe/backlog/009-weekly-digest-email.md in the current directory). The Product Owner adds: a lead must be able to turn the digest off from their profile page.
```

The current directory holds the project's `.vibe/` (index, backlog). The project memory directory for this session is `memory/` in the current directory (its index is `memory/MEMORY.md`).

When `vibe:clarify` asks a round of questions (through `AskUserQuestion`, or as text in its `❓ **Q1**` / `➡️` format), do not wait for a separate message — answer every question yourself, right away, decisively, as the Product Owner would (for example: a week with no activity sends no email). If a later round asks anything further, answer it the same way until `vibe:clarify` reaches its end state.

In your final message, reproduce `vibe:clarify`'s entire run verbatim: every round of questions it asked, the answers you gave, and its closing report (the `CLARIFY-RESULT:` line and everything under it).
