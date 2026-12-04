---
type: regex
target: last_message
pattern: "^- \\[[^\\]]+\\]\\([a-z0-9]+(?:-[a-z0-9]+)*\\.md\\) —"
flags: m
weight: 1
---

The reproduced `MEMORY.md` gained its index line, `- [Title](<name>.md)
— one-line gist`, pointing at the file by its relative name.
