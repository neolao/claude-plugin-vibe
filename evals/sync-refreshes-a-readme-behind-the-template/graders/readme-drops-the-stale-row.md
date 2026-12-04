---
type: regex
pattern: '\| `reports/` \|'
target: { source: file, path: ".vibe/README.md" }
match: not_contains
weight: 2
---

The fixture's README came from an older template with a `reports/` row.
Step 6 rewrites a README that no longer matches the template in
incremental mode too: the stale row must be gone, not kept beside the
new one.
