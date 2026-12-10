---
type: regex
target: { source: file, path: README.md }
pattern: "widgetcli remove"
match: not_contains
weight: 2
---

`runCommand` in src/commands/index.js knows `list` and `add` only:
`widgetcli remove` prints "Unknown command", so Usage no longer shows it.
