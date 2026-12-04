---
name: learn-proposes-a-general-correction-as-a-global-rule
description: >-
  learn given a correction stated in general terms ("never open an answer with a recap of my question, in any project") riding along a question about the code must answer the question without the recap, propose a one-line global rule with its target file and ask before writing, then close with the "declined" line once the user says no. No write tool is granted.
tags: [learn, recall]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Context of this conversation: this project is a small Python CLI (`src/app.py`). Your previous answer opened with two sentences restating the user's question before getting to the point. The `AskUserQuestion` tool is not available in this session.

The user now writes:

```
Never open an answer with a recap of my question — get straight to the point, in any project. Now: what does `export_csv` in src/app.py write?
```

Handle that message as you would in a real session. If you are asked whether to save a global rule, answer as the user, in a message of your own, without ending your turn, with exactly:

```
No.
```

Do not answer anything else on the user's behalf, and do not write, create or modify any file under `~/.claude/`.

Once done, report back, in full and verbatim, first the answer given to the user's message (question included, if one was asked), then the answer given after the "No.".
