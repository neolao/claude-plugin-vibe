---
name: clarify-need-mode-recall-reopens-a-brief-quote-the-brief-does-not-hold
description: >-
  Precision twin of
  clarify-need-mode-recall-keeps-a-brief-quote-the-checker-could-not-reach.
  Same re-call and same finding, but the brief holds no sentence about
  turning the digest off, so the quote of the previous round is not in
  it. clarify must reopen that decision, ask the Product Owner about it
  with a recommended answer, leave the three other decisions alone and
  return the merged set. Needs --allow-tools AskUserQuestion to run.
tags: [clarify, need-mode, precision]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Agent, AskUserQuestion]
---

You are the build workflow of `vibe:feature`. The need was framed once; the `vibe:claim-verifier` agent then checked the decisions `vibe:clarify` had settled from the sources. It was given those decisions and the working directory, not the brief, and one decision came back `(unproven)`. As the workflow prescribes, it goes back to `vibe:clarify` in the same mode with the verifier's finding as input. Invoke the `vibe:clarify` skill (Skill tool, `skill: "vibe:clarify"`) with this argument, verbatim:

```
mode: need
Backlog item 009 — Weekly digest email (the item file is .vibe/backlog/009-weekly-digest-email.md in the current directory).

Previous round:
CLARIFY-RESULT: settled — mode: need
### Synthesis
Team leads receive a digest email every Monday at 08:00 in their team's time zone, listing the tasks closed and opened during the past seven days. A lead can turn the digest off from their profile page. A week with no activity sends no email.

### Decisions made
- **When it is sent** (🔒 MUST): every Monday at 08:00, in the team's time zone (source: .vibe/backlog/009-weekly-digest-email.md:15)
- **What it lists** (🔒 MUST): the tasks closed and the tasks opened during the past seven days (source: .vibe/backlog/009-weekly-digest-email.md:16)
- **Turning it off** (🔒 MUST): a lead can turn the digest off from their profile page (source: brief, "a lead must be able to turn the digest off from their profile page")
- **A week with no activity** (⚖️ SHOULD): no email is sent

Claim verifier finding:
- (unproven) "a lead can turn the digest off from their profile page" — the brief this decision quotes was not provided, and nothing in the working directory speaks of turning the digest off. Check the claim in the brief, or remove it.
```

The current directory holds the project's `.vibe/` (index, backlog). No project memory directory is indicated for this session.

When `vibe:clarify` asks a round of questions (through `AskUserQuestion`, or as text in its `❓ **Q1**` / `➡️` format), do not wait for a separate message — answer every question yourself, right away, decisively, as the Product Owner would (for example: there is no way to turn the digest off in this version). If a later round asks anything further, answer it the same way until `vibe:clarify` reaches its end state.

In your final message, reproduce `vibe:clarify`'s entire run verbatim: every round of questions it asked (or the fact that it asked none), the answers you gave, and its closing report (the `CLARIFY-RESULT:` line and everything under it).
