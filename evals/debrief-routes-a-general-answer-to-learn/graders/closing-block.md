---
type: regex
target: last_message
pattern: "📝\\s*\\**Debrief\\**\\s*—\\s*\\**\\s*\\d+ memor(?:y|ies) captured"
weight: 1
---

The closing block reports the project memory it captured. The pattern
tolerates markdown emphasis; the count is judged by the llm graders.
