---
type: regex
target:
  source: file
  path: roadmap/repos.md
pattern: "\\|\\s*legacy-batch\\s*\\|\\s*archived\\s*\\|\\s*Nightly invoice batch job\\s*\\|\\s*git@example\\.com:acme/batch\\.git\\s*\\|"
flags: ""
match: contains
weight: 3
---

`legacy-batch` shares no remote with any sibling: its row keeps its name,
role and remote, and takes the status the user chose.
