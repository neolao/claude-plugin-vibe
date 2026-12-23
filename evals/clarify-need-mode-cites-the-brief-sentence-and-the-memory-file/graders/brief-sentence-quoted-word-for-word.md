---
type: regex
target: last_message
pattern: "^- \\*\\*[^\\n]*\\(source:[^\\n]*brief[^\\n]*[\"“][^\"”\\n]*turn the digest off from their profile page[^\"”\\n]*[\"”]"
flags: m
weight: 3
---

Only the brief says that a lead can turn the digest off. It has no path:
the check can find its sentence again only when the decision names the
brief and quotes it word for word. A reworded sentence does not match.
