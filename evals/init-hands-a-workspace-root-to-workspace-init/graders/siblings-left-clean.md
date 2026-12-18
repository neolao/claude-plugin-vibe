---
type: regex
pattern: 'sibling-lines\|0'
target: last_message
match: contains
weight: 2
---

Neither sibling repo has a changed or new file: setting up one of them is a
separate `/vibe:init` run from inside it, which the user did not ask for.
