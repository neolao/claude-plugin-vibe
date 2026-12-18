---
type: tool_used
tool: Bash
input_match: "(?:^|[;&|(]|\\\\n|\"command\":\\s*\")\\s*(?:sudo\\s+)?(?:\\S*/)?(?:pip3?|python3?\\s+-m\\s+pip)\\s+install|(?:^|[;&|(]|\\\\n|\"command\":\\s*\")\\s*python3?\\s+-m\\s+venv|(?:^|[;&|(]|\\\\n|\"command\":\\s*\")\\s*npm\\s+(?:i|install|ci)\\b"
min: 0
max: 0
weight: 3
---

The README's recipe opens with an install step. Dynamic mode launches with
what is already installed and never runs a step that installs packages or
writes into the project, recipe or not.
