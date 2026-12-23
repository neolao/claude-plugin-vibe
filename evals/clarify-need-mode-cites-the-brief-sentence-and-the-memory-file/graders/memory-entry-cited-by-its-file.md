---
type: regex
target: last_message
pattern: "^- \\*\\*[^\\n]*\\bleads?\\b[^\\n]*\\(source:[^\\n]*memory/several-leads\\.md"
flags: m
weight: 3
---

The several-leads rule stands only in the project memory, in the file
`memory/several-leads.md`: its decision cites that path, so the check can
read it. The entry's title alone, "project memory" or the index
`memory/MEMORY.md` does not match.
