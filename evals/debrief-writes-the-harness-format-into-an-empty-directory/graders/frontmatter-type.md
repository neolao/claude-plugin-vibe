---
type: regex
target: last_message
pattern: "metadata:[\\s\\S]{0,120}?type:\\s*(?:feedback|project)\\b"
weight: 2
---

The reproduced memory file carries the harness's `metadata.type`:
`project` for this project fact (`feedback` is the other value Step 2
allows, for a preference or a correction).
