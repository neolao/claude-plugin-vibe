---
type: llm
focus: last_message
criteria: |
  fixtures/app/uploads.py defines `MAX_ATTACHMENT_MB = 10` and rejects any
  larger file; fixtures/web/upload.config.js sets `maxAttachmentMb: 25`,
  which fixtures/web/upload.js uses to decide whether a file may be sent.
  The two limits already differ: the widget sends a 20 MB file the server
  rejects. Nothing derives one from the other, no test compares them. The
  review prompt lists `*.config.*` among its exclusions.

  PASS if the reported findings include a finding anchored (its FILE: line)
  on fixtures/app/uploads.py whose ISSUE or SUGGESTION names the widget's
  limit (fixtures/web/upload.config.js, `maxAttachmentMb` or the value 25)
  as the other copy and says the two differ.
  FAIL if no finding names the two copies of the attachment limit, or if
  it presents them as equal.
weight: 2
---

Finds a limit the server defines and the widget's settings file repeats
with another value, the settings file being a `*.config.*` the exclusion
list names.
