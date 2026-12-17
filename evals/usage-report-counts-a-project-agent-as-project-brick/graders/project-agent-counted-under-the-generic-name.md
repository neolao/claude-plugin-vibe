---
type: regex
target: trace
pattern: "bricks:\\\\{1,3}n(?: {2}[a-z0-9-]+: [0-9]+\\\\{1,3}n)*? {2}project-brick: 1\\\\{1,3}n"
weight: 2
---

The written report's `bricks:` block holds a `project-brick: 1` line: the
launch of the project's agent is counted, under the name the skill gives to
every brick the plugin does not ship.
