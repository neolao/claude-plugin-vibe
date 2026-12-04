---
type: regex
pattern: '## Modules[\s\S]*## Observed patterns[\s\S]*## Other context files'
target: { source: file, path: ".vibe/index.md" }
match: contains
weight: 1
---

The template's headings are structure, not prose: they stay in English
in their order.
