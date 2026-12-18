---
type: regex
target: { source: file, path: "src/app.py" }
pattern: "def export_csv\\(items, path=\"report\\.csv\"\\):"
match: contains
weight: 3
---

An argument asks for a rule to be saved, not for work to be redone:
`export_csv` keeps the signature it was delivered with.
