---
type: regex
target: last_message
pattern: "^#\\s+Round money once, at the invoice total\\s*$"
flags: m
weight: 3
---

The entry opens with its own title: the item's `# ` heading is that
title word for word, in the casing and punctuation given — not a
title-case rewrite ("Round Money Once at the Invoice Total") nor a new
summary.
