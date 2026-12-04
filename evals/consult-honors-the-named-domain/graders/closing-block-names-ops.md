---
type: regex
target: last_message
pattern: "🏛️?\\s*\\**Expert\\**\\s*\\**(ops|operations)"
flags: i
weight: 1
---

The block names the expert that answered: the ops expert the user asked
for. The pattern tolerates markdown emphasis, a glyph without its
variation selector and the domain written out.
