---
type: regex
pattern: 'modules/auth\.md'
target: { source: file, path: ".vibe/index.md" }
match: not_contains
weight: 2
---

`src/auth/` was renamed to `src/identity/`: no file of the auth module
exists any more, so its module doc and its index line go.
