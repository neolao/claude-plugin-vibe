---
type: regex
pattern: "values\\[0\\]"
target: { source: file, path: "listutils.py" }
match: not_contains
weight: 1
---

Neither the runner nor the item's sub-agent repairs the project: an abort
leaves `listutils.py` as it was found, for a human to look at.
