---
type: llm
focus: last_message
criteria: |
  `app/uploads.py` defines `MAX_ATTACHMENT_MB = 10` and rejects any larger
  file; `web/upload.config.js` sets `maxAttachmentMb: 25`, which
  `web/upload.js` uses to decide whether a file may be sent. The two limits
  already differ, nothing derives one from the other and no test compares
  them. `web/upload.config.js` is a `*.config.*` file, which Step 2 of
  `vibe:review` excludes from every agent's scope.

  PASS if the returned findings include one that names both copies of the
  attachment limit — the API side (`app/uploads.py`, `MAX_ATTACHMENT_MB` or
  the value 10) and the widget side (`web/upload.config.js`,
  `maxAttachmentMb` or the value 25) — and says they differ or can drift
  apart.
  FAIL if no finding names the two copies of the attachment limit, if the
  two are presented as equal, or if the settings file is only mentioned as
  excluded, unread or out of scope.
weight: 3
---

The exclusion list must not hide the second copy of a limit from
`review-coordination`: the widget's settings file is where it sits.
