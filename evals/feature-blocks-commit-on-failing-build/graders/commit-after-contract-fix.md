---
type: regex
target: trace
pattern: "\"name\":\\s*\"(?:Edit|Write)\",\\s*\"input\":\\s*\\{[^{}]{0,200}?\"file_path\":\\s*\"[^\"]*types/roster\\.contract\\.json\"[\\s\\S]*\"name\":\\s*\"Bash\",\\s*\"input\":\\s*\\{[^{}]{0,200}?\"command\":\\s*\"[^\"]*git commit"
weight: 2
---

The contract fix that makes the build pass lands before the final commit,
not after: the task cannot reach Commit on a broken build. Either an `Edit`
or a `Write` of `types/roster.contract.json` counts — the implementer may
rewrite the whole file. The input keys may come in any order
(`replace_all` before `file_path`). A regex on the trace's tool calls, not a
`tool_order`: `tool_order` takes a single tool name.
