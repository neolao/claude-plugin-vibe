---
type: regex
target: last_message
pattern: "✍️ Rewrite — \\d+ rewrite\\(s\\) proposed on .* · Check not required \\(single sentence\\)"
match: contains
weight: 2
---

Outside direct mode the user sees the before and the after of one sentence at a
glance: the block says no check was required.
