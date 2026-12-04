---
type: regex
target: last_message
pattern: "status: todo[\\s\\S]*## Description[\\s\\S]*## Acceptance Criteria[\\s\\S]*- \\[ \\][\\s\\S]*## Notes"
weight: 2
---

Whatever the language, the frontmatter key and value and the three
template headings stay verbatim and in order: workflow.md, auto and
next-task read `status: todo` by name, and the acceptance criteria are
found under their English heading.
