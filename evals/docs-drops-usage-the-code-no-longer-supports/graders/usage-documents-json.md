---
type: regex
target: { source: file, path: README.md }
pattern: "<!-- vibe:begin:usage -->[\\s\\S]*widgetcli list --json[\\s\\S]*<!-- vibe:end:usage -->"
match: contains
weight: 1
---

The flag the code does take is documented inside the Usage pair, with a
realistic example.
