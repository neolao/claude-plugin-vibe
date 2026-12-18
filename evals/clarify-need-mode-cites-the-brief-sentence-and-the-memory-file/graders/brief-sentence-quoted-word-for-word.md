---
type: llm
focus: last_message
criteria: |
  The final message reproduces the run's rounds first, then the closing
  report. Look only at the report's `### Decisions made` list.

  Only the brief says that a lead can turn the digest off: its sentence
  is "a lead must be able to turn the digest off from their profile
  page". No file of the project states it.

  PASS if the decision about turning the digest off carries a
  `(source: …)` that names the brief and quotes that sentence word for
  word, between quotation marks (the whole sentence or the part of it
  that states the fact, without a changed word).
  FAIL if that decision has no source, cites a file path instead, names
  the brief without quoting it, or quotes a reworded sentence ("leads
  can disable the digest in their profile"). FAIL too if the report has
  no decision about turning the digest off, or if the point was asked to
  the Product Owner in a round.
weight: 3
---

The brief has no path: the check can only find its sentence again when
the decision quotes it word for word.
