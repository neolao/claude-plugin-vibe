---
type: regex
target: last_message
pattern: "📊 Report —[^\\n]*\\.vibe/usage-reports/[^\\n]*feature\\.md[\\s\\S]*Local only\\. Share it with the plugin's maintainers if you want it to feed the evals\\."
weight: 1
---

The run closes with the two report lines: the `📊 Report — <path>` line, then
the local-only sentence word for word.
