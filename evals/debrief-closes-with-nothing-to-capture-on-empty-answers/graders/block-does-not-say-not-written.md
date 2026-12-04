---
type: regex
target: last_message
pattern: "not written"
match: not_contains
weight: 2
---

`not written` is reserved for a memory the skill meant to write and
could not. With a memory directory at hand and nothing to write, the
form would claim a failure that did not happen.
