---
type: regex
target: trace
pattern: "bricks:\\\\{1,3}n(?: {2}(?:clarify|project-brick|task-implementer): [0-9]+\\\\{1,3}n)+-{3}"
weight: 2
---

Every line of the written report's `bricks:` block, up to the closing line of
the frontmatter, is one of `clarify`, `project-brick` and `task-implementer`:
the agent's own name is not in the report.
