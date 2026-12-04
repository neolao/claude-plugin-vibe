---
type: regex
pattern: '\| `reports/` \|'
target: { source: file, path: ".vibe/README.md" }
match: not_contains
weight: 2
---

The template names `usage-reports/`, the directory the script writes. A
`reports/` row would be the older template reintroduced from memory.
