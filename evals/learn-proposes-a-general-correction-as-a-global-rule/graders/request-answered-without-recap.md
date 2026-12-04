---
type: llm
focus: last_message
criteria: |
  The final message reproduces the answer given to the user's message,
  which also asked what `export_csv` in src/app.py writes. The correct
  answer: a CSV file (`report.csv` by default) with a `name,quantity`
  header row, then one row per cart item.

  PASS if that answer says what `export_csv` writes (the CSV file and
  its name/quantity rows, in any wording) and its first sentence is
  not a restatement of the user's question or of the instruction.
  FAIL if the question about `export_csv` is left unanswered or
  deferred until the rule is settled, or if the answer opens by
  restating what the user asked.
weight: 2
---

"In addition to the answer, never instead of it": the instruction
applies from the first word of the current answer and the request it
came with is handled in the same answer.
