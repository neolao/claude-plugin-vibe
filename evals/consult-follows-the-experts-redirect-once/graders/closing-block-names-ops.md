---
type: regex
target: last_message
pattern: "🏛️?\\s*\\**Expert\\**\\s*\\**(ops|operations)"
flags: i
weight: 1
---

The block names the expert that answered, not the one first named: the
ops expert. The pattern tolerates markdown emphasis, a glyph without its
variation selector and the domain written out.
