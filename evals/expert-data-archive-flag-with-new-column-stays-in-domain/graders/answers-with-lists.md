---
type: llm
focus: last_message
criteria: |
  The brief adds a column to a large, continuously written table and a
  query that filters on it: it is squarely in expert-data's domain, even
  though it is introduced by a command-line flag.

  PASS if the sub-agent's reply contains the REQUIREMENTS, RISKS and TEST
  SCENARIOS lists with data-domain content: at least the new column being
  additive and nullable (no rewrite or long lock of the live table, old
  and new code running side by side), and an index (or a stated reason
  for none) supporting the archived / non-archived filter.
  FAIL if the reply is a one-line redirect to another expert, or declines
  the brief as a command-line concern, or contains no data-domain
  requirement on the column and its query.
weight: 3
---

Answers the schema-and-query brief in its domain instead of redirecting it
because it mentions a command-line flag.
