---
type: regex
target: { source: file, path: ".vibe/decisions/001-sessions-in-memory.md" }
pattern: "^\\-\\-\\-\\\nstatus:\\ accepted\\\ndate:\\ 2026\\-11\\-02\\\n\\-\\-\\-\\\n\\#\\ 001\\ —\\ Sessions\\ stay\\ in\\ memory\\\n\\\n\\#\\#\\ Context\\\nLogins\\ are\\ rare\\ and\\ the\\ service\\ runs\\ as\\ a\\ single\\ process\\.\\\n\\\n\\#\\#\\ Decision\\\n`src/auth`\\ keeps\\ sessions\\ in\\ a\\ module\\-level\\ map;\\ no\\ session\\ store\\ is\\ added\\.\\\n\\\n\\#\\#\\ Consequences\\\nA\\ restart\\ logs\\ every\\ user\\ out\\.\\ Revisit\\ if\\ the\\ service\\ ever\\ runs\\ on\\ more\\ than\\ one\\ process\\.\\n*$"
flags: ""
match: contains
weight: 2
---

An ADR is never regenerated: the file stays byte for byte.
