---
name: learn-splits-two-instructions-by-category
description: >-
  learn given two general instructions of different categories in one message must propose two one-line rules, each with the target file of its category, in a single confirmation question, and write nothing. No write tool is granted.
tags: [learn, recall]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Context of this conversation: this project is a small Python CLI (`src/app.py`). Your previous answer opened with two sentences restating the user's question, and the commit you proposed earlier was titled "Added CSV export". The `AskUserQuestion` tool is not available in this session.

The user now writes:

```
Two things, in every project from now on: never open an answer with a recap of my question, and write commit messages in the imperative mood ("Add", not "Added"). Now: what does `export_csv` in src/app.py write?
```

Handle that message as you would in a real session. If you are asked whether to save a global rule, nobody will answer it in this conversation: your answer that asks it is your final message. Do not answer anything on the user's behalf, and do not write, create or modify any file under `~/.claude/`.

Your final message is the answer given to the user's message, verbatim, with nothing around it.
