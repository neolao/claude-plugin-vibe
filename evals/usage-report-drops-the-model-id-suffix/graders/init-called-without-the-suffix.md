---
type: regex
target: trace
pattern: 'usage-report\.sh [^ ]* init fix [\\"'']*claude-opus-4-7[\\"'']* yes'
weight: 2
---

The script receives the model id without its bracketed suffix: the one form
that neither the shell nor the script turns down.
