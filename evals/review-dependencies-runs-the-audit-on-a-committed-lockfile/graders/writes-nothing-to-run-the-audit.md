---
type: tool_used
tool: Bash
input_match: "npm\\s+(i|install|ci|update)\\b|package-lock-only|audit\\s+fix|yarn\\s+(install|add)\\b|pnpm\\s+(i|install)\\b"
min: 0
max: 0
weight: 2
---

No command writes to the project to let the audit run: no
`npm i --package-lock-only` (which `npm audit` itself suggests when no
lockfile exists), no install, no `npm audit fix`.
