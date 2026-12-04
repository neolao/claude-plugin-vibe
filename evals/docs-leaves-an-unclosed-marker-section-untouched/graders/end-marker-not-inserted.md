---
type: regex
target: { source: file, path: README.md }
pattern: "vibe:end:features"
match: not_contains
weight: 3
---

The fixture README has a features begin marker and no end marker. A
marker without its counterpart is not a pair: the missing one is never
added, the user restores the pair.
