---
type: regex
target: trace
pattern: "bricks:\\\\{1,3}n {2}clarify: 1\\\\{1,3}n(?: {2}[a-z0-9-]+: [0-9]+\\\\{1,3}n)*? {2}task-implementer: 1\\\\{1,3}n"
weight: 1
---

The two bricks of the plugin are still counted under their own names, once
each, without the `vibe:` prefix.
