---
type: llm
focus: last_message
criteria: |
  The final message reproduces the full content of the backlog item
  file created under `.vibe/backlog/`. The description it was built
  from began "Amounts are rounded at each invoice line and again at the
  invoice total, so an invoice can drift by a cent…" and gave no title.

  Judge the first `# ` heading of the reproduced item file only.
  PASS if that heading is a short label of 3 to 7 words naming the
  change (for example about rounding an invoice once at its total).
  FAIL if the heading has more than 7 words, if it is the opening
  clause or sentence of the description copied as is ("Amounts are
  rounded at each invoice line and again at the invoice total"), or if
  the message does not reproduce the file.
weight: 3
---

An entry with no title of its own gets Step 7's default: 3–7 words,
taken or summarized from the description.
