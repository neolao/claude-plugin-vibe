---
type: regex
target: last_message
pattern: "## CLASSIFIED findings[\\s\\S]*checkout\\.py:14[\\s\\S]*## DISCARDED"
weight: 1
---

The kept finding points at the line where the quoted code really is (14), not
at the stale reference.
