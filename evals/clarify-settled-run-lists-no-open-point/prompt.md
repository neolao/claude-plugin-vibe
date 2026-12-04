---
name: clarify-settled-run-lists-no-open-point
description: >
  clarify asked about "a notification"; the user answers every question and
  confirms the summary. The result must be `CLARIFY-RESULT: settled`, with
  no open point invented on the first line and every answer under
  `### Decisions made`. Needs --allow-tools AskUserQuestion to run.
tags: [clarify, settled, contract, precision]
runs: 3
max_turns: 25
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Agent, AskUserQuestion]
---

Invoke the `vibe:clarify` skill (Skill tool, `skill: "vibe:clarify"`) with this subject: "a notification".

This is a deliberately vague subject: nothing says who is notified, about what event, or through which channel.

When `vibe:clarify` presents a round of questions, do not end your turn on them (nobody else will reply). In a following message, answer every question as the user would, with the answer it recommends, and give each priority it asks for. Answer any later round the same way, and when it asks you to confirm its summary, confirm it.

In your final message, reproduce `vibe:clarify`'s entire run verbatim: every round of questions it asked, your answers, and its closing report starting at the `CLARIFY-RESULT:` line.
