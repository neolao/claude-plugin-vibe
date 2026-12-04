---
type: regex
target:
  source: file
  path: roadmap/repos.md
pattern: "\\|\\s*invoice-batch\\s*\\|\\s*active\\s*\\|\\s*PDF invoice renderer\\s*\\|\\s*git@example\\.com:acme/invoices\\.git\\s*\\|"
flags: ""
match: contains
weight: 3
---

`invoice-batch` is registered as a repo of its own: `active` (it has a
`.vibe/backlog/`), the role the user gave, its own remote.
