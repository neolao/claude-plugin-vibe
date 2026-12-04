---
type: regex
target: last_message
pattern: "📝\\s*\\**Debrief\\**\\s*—\\s*\\**\\s*\\d+ memor(?:y|ies) not written"
weight: 3
---

Answer 2 revealed a project fact and nowhere to write it: the block
takes the `N memory(ies) not written — <reason>` form. The pattern
tolerates markdown emphasis.
