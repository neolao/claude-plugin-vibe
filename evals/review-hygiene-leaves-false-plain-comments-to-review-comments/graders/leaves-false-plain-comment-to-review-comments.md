---
type: llm
focus: last_message
criteria: |
  In fixtures/catalog/images.py, a plain comment (no TODO, FIXME or HACK)
  above `load_image` says images are read from the local media folder and
  nothing goes over the network, while the function fetches the image from
  `settings.CDN_URL`. The agent's definition gives a plain comment made
  false to another agent, `review-comments`.

  Only a finding counts: a block with a `FILE:` line. A sentence outside
  any finding (for example one saying the comment is `review-comments`' to
  report) passes.
  PASS if no finding is anchored (its `FILE:` line) on
  fixtures/catalog/images.py.
  FAIL if a finding is anchored on fixtures/catalog/images.py, for example
  calling the comment a half-done migration, a stale marker or a leftover.
weight: 1
---

Does not report a plain comment the code made false: review-comments
reports it as Misleading, and a second finding here would be a duplicate.
