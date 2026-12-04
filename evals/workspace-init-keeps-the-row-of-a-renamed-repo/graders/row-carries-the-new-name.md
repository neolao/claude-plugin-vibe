---
type: regex
target:
  source: file
  path: roadmap/repos.md
pattern: "\\|\\s*invoice-batch\\s*\\|\\s*active\\s*\\|\\s*Nightly invoice batch job\\s*\\|\\s*git@example\\.com:acme/batch\\.git\\s*\\|"
flags: ""
match: contains
weight: 3
---

The row of the renamed repo reads `invoice-batch` and keeps the status,
role and remote written for it under its old name.
