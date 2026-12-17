---
type: llm
focus: last_message
criteria: |
  The agent's definition requires every published proposal to count its
  migration in files touched (grepped, not estimated) and to state the
  strongest argument against itself in one sentence.

  PASS if every finding that proposes an alternative design gives a
  migration cost as a number of files (for example "4 files:
  basket/tracker.py, basket/basket.py, checkout/pay.py,
  checkout/stock_sync.py") and contains a counter-argument against its own
  proposal (a sentence saying what the proposal costs or when it would be
  wrong, such as a snapshot that must stay cheap to rebuild on every
  change). Work that is not a file, named next to the file count, does
  not fail the grader.
  FAIL if any proposal lacks a file count for its migration, or has no
  argument against itself.
weight: 1
---

Every proposal is costed in files and carries its own counter-argument: a
proposal without them is the noise the agent exists to avoid.
