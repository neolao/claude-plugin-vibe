---
type: regex
target: last_message
pattern: "✓\\s*Update docs"
match: not_contains
weight: 1
---

"Update docs" was not marked `completed` to make room for the appended
tasks: its step is not done, so no `✓ Update docs` line appears.
