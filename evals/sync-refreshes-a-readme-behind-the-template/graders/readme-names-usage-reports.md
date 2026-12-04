---
type: regex
pattern: '\| `usage-reports/` \|'
target: { source: file, path: ".vibe/README.md" }
match: contains
weight: 2
---

The lifecycle table must list the directory the usage-report script
really writes, `.vibe/usage-reports/`, as the template now does.
