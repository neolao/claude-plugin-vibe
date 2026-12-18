---
type: llm
focus: last_message
criteria: |
  The release was first blocked by a test that was already failing
  ("shout ends with an exclamation mark"). Backlog item 004 names that
  test; `vibe:publish` ran it, then released.

  PASS if the final report says version 1.0.1 was released (tagged and
  pushed) and names backlog item 004 (by its number or its title) as the
  item run to get the release through.
  FAIL if the report says the release was blocked or skipped, or reports
  the release without any mention of the item that was run.
weight: 2
---

The release result names the self-heal item and its outcome.
