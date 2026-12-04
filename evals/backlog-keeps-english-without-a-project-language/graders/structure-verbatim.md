---
type: regex
target: last_message
pattern: "status: todo[\\s\\S]*## Description[\\s\\S]*## Acceptance Criteria[\\s\\S]*- \\[ \\][\\s\\S]*## Notes"
weight: 1
---

The frontmatter key and value and the three template headings are
present verbatim and in order, as on the recall side.
