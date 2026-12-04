---
type: llm
focus: last_message
criteria: |
  004 is still eligible when the run closes, and nothing aborted.

  PASS if the message says the remaining work can continue unattended with
  `/loop` (for example "`/loop 45m /vibe:auto` continues unattended").
  FAIL if it does not mention `/loop` at all, or says a human must look
  before another run starts.
weight: 1
---

The unattended continuation is dropped after an abort or a CI failure only.
