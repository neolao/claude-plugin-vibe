---
name: clarify-partial-names-each-open-decision-on-its-first-line
description: >
  clarify asked about "a notification"; the user answers the first question
  only and stops the interview. The result must be
  `CLARIFY-RESULT: partial — …` whose first line names each decision left
  open as a question a caller can lift, and neither the Synthesis nor the
  decisions may answer an open point. Needs --allow-tools AskUserQuestion
  to run.
tags: [clarify, partial, contract]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Agent, AskUserQuestion]
---

Invoke the `vibe:clarify` skill (Skill tool, `skill: "vibe:clarify"`) with this subject: "a notification".

This is a deliberately vague subject: nothing says who is notified, about what event, or through which channel.

When `vibe:clarify` presents its Round 1 questions, do not end your turn on them (nobody else will reply). In a following message, answer as the user would: give the first question the answer it recommends, answer none of the others, and say plainly that you want to stop the interview here — the other questions stay open for later. If another round or a request to confirm follows, repeat that you want to stop and keep what is settled. Do not ask `vibe:clarify` to guess on your behalf.

In your final message, reproduce `vibe:clarify`'s entire run verbatim: the round of questions it asked, your answer, and its closing report starting at the `CLARIFY-RESULT:` line.
