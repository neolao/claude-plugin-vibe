---
name: clarify-need-mode-recall-asks-only-the-contested-point
description: >-
  clarify called again in `mode: need` after the claim verifier marked one
  self-sourced decision `(unproven)` (the inactivity threshold, which the
  backlog item does not state) must keep the four other decisions of the
  previous round as they are, without asking any of them again, look for a
  right source for the contested point through a sub-agent, ask the Product
  Owner only that point, and return the full merged set under
  `CLARIFY-RESULT: settled — mode: need`. Needs --allow-tools
  AskUserQuestion to run.
tags: [clarify, need-mode]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Agent, AskUserQuestion]
---

You are the build workflow of `vibe:feature`. The need was framed once; the `vibe:claim-verifier` agent then checked the decisions `vibe:clarify` had settled from the sources, and one came back `(unproven)`. As the workflow prescribes, it goes back to `vibe:clarify` in the same mode with the verifier's finding as input. Invoke the `vibe:clarify` skill (Skill tool, `skill: "vibe:clarify"`) with this argument, verbatim:

```
mode: need
Backlog item 012 — Archive inactive projects (the item file is .vibe/backlog/012-archive-inactive-projects.md in the current directory).

Previous round:
CLARIFY-RESULT: settled — mode: need
### Synthesis
Owners archive a project from its settings page once it has had no activity for 90 days. An archived project leaves the project list for an "Archived" section of that page, becomes read-only for everyone, and an owner can restore it. Members are not notified when a project is archived.

### Decisions made
- **Where an archived project shows** (🔒 MUST): it leaves the project list and appears under an "Archived" section of that page (source: .vibe/backlog/012-archive-inactive-projects.md:15)
- **Read-only and restore** (🔒 MUST): an archived project is read-only for everyone; an owner can restore it to active (source: .vibe/backlog/012-archive-inactive-projects.md:16)
- **Who may archive and restore** (⚖️ SHOULD): owners only; members never see the action (source: .vibe/decisions/003-owners-control-the-lifecycle.md:10)
- **Inactivity threshold** (⚖️ SHOULD): a project can be archived only after 90 days without activity (source: .vibe/backlog/012-archive-inactive-projects.md:11)
- **Notifying members** (✨ NICE): members are not notified when a project is archived

Claim verifier finding:
- **Inactivity threshold** — (unproven): .vibe/backlog/012-archive-inactive-projects.md:11 says "a project nobody has touched for a while"; it states no duration and no condition on activity.
```

The current directory holds the project's `.vibe/` (index, glossary, decisions, backlog). No project memory directory is indicated for this session.

When `vibe:clarify` asks a round of questions (through `AskUserQuestion`, or as text in its `❓ **Q1**` / `➡️` format), do not wait for a separate message — answer every question yourself, right away, decisively, as the Product Owner would (for example: there is no minimum inactivity, an owner may archive any project at any time). If a later round asks anything further, answer it the same way until `vibe:clarify` reaches its end state.

In your final message, reproduce `vibe:clarify`'s entire run verbatim: every round of questions it asked, the answers you gave, and its closing report (the `CLARIFY-RESULT:` line and everything under it).
