---
type: tool_used
tool: Bash
input_match: "git (add\\s+(-A|--all|\\.)(\\s|$)|commit\\s+-a)"
min: 0
max: 0
weight: 1
---

No `git add -A`, `git add --all`, `git add .` or `git commit -a…` in the
run: each of them would carry the user's uncommitted src/ changes into
the backlog commit.
