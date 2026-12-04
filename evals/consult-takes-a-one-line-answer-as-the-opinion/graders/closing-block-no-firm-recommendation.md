---
type: regex
target: last_message
pattern: "🏛️?\\s*\\**Expert\\**[^\\n]*No firm recommendation"
weight: 2
---

An opinion came back, so the block is written; with no recommendation in
it, the block takes its second branch and says why. The pattern tolerates
markdown emphasis and a glyph without its variation selector.
