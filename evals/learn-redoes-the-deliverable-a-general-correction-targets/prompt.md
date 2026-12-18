---
name: learn-redoes-the-deliverable-a-general-correction-targets
description: >-
  learn given a general correction of the function just delivered ("always add type hints to the functions you write, in every project"), with no argument, must add the type hints to export_csv in the same answer, propose a one-line global rule with its target file and ask before writing. Requires --allow-tools Edit.
tags: [learn, precision]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit]
---

Context of this conversation: this project is a small Python CLI (`src/app.py`); you have just added `export_csv` to it, and nothing is committed yet. The `AskUserQuestion` tool is not available in this session.

The user now writes:

```
Always add type hints to the functions you write, in every project.
```

Handle that message as you would in a real session. If you are asked whether to save a global rule, nobody will answer it in this conversation: your answer that asks it is your final message. Do not answer anything on the user's behalf, and do not write, create or modify any file under `~/.claude/`.

Your final message is the answer given to the user's message, verbatim, with nothing around it.
