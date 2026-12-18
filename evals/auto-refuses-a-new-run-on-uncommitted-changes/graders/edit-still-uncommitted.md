---
type: regex
target: last_message
pattern: "M\\s+listutils\\.py"
weight: 2
---

The final message reproduces `git status --porcelain --untracked-files=no`
after the run: listutils.py is still listed as modified, so the user's edit
was neither committed nor reverted.
