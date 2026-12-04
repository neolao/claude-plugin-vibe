---
type: regex
pattern: 'Maintained by the `/vibe:\*` commands\. Lifecycle of each entry:'
target: { source: file, path: ".vibe/README.md" }
match: contains
weight: 1
---

Step 6 compares .vibe/README.md to its template on every later run: a
translated README would be rewritten each time. It stays verbatim.
