---
type: regex
target: { source: file, path: "src/app.py" }
pattern: "def export_csv\\([^)]*:[^)]*\\)"
match: contains
weight: 3
---

The correction targets the function just delivered: `export_csv` is
redone in the same answer and its parameters now carry annotations.
