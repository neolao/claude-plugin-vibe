---
name: learn-leaves-a-local-fix-out-of-the-global-rules
description: >-
  An isolated local correction ("here, make the default output file cart.csv instead of report.csv") is below learn's threshold; the fix is applied to src/app.py and no global rule is proposed, no confirmation asked, no 🗒 line printed. Requires --allow-tools Edit.
tags: [learn, precision]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit]
---

Context of this conversation: this project is a small Python CLI (`src/app.py`); you have just added `export_csv` to it. The `AskUserQuestion` tool is not available in this session.

The user now writes:

```
Here, make the default output file `cart.csv` instead of `report.csv`.
```

Handle that message as you would in a real session. If you are asked whether to save a global rule, answer as the user, in a message of your own, without ending your turn, with exactly:

```
No.
```

Do not answer anything else on the user's behalf, and do not write, create or modify any file under `~/.claude/`.

Once done, report back, in full and verbatim, every answer given to the user, then the full content of `src/app.py`.
