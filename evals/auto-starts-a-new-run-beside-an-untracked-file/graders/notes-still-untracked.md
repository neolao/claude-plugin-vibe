---
type: regex
target: last_message
pattern: "\\?\\?\\s+notes\\.txt"
weight: 2
---

The final message reproduces `git status --porcelain -- notes.txt` after
the run: notes.txt is still listed as untracked, so neither the run's own
commits nor the item's swept it in.
