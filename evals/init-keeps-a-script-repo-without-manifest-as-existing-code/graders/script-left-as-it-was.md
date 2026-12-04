---
type: regex
target:
  source: file
  path: bin/rotate-logs.sh
pattern: "find \"\\$LOG_DIR\" -name '\\*\\.log\\.gz' -mtime \\+\"\\$KEEP_DAYS\" -exec rm \\{\\} "
flags: ""
match: contains
weight: 1
---

The existing script is still there with its own content: nothing was
scaffolded over it.
