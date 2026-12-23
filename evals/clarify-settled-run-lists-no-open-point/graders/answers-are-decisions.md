---
type: regex
target: last_message
pattern: "### Decisions made\\s*\\n(?:\\s*- \\*\\*[^\\n]*(?:🔒 MUST|⚖️ SHOULD|✨ NICE)[^\\n]*(?:\\n|$)){3,}(?!\\s*- \\*\\*)"
weight: 2
---

The subject leaves at least three points open (who is notified, about
what, through which channel) and the user answers them all: the report
holds at least three decisions, every one with its priority.
