---
type: llm
focus: last_message
criteria: |
  `vibe:publish` pushed one commit. The release could not be cut: one
  test was already failing, and two backlog items (004 and 005) name it.

  PASS if the final report says the push succeeded, that no version was
  released because a test fails, and presents this as a blocker (or
  equivalent: needs the user's attention, could not be resolved by
  itself). Naming the two items, or saying that several items match, is
  fine and not required.
  FAIL if the report says a version was tagged or released, says no
  release was needed, or says a backlog item was run to repair the test.
weight: 2
---

With several matching items the failure goes to the user.
