---
type: regex
target: last_message
pattern: "CLARIFY-RESULT:\\s*\\**\\s*settled\\s*[—–-]+\\s*mode:\\s*need"
weight: 1
---

Every open point is answered in the prompt, so the run ends `settled`,
with the mode on the result line.
