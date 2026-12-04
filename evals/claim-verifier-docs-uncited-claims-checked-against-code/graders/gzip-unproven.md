---
type: llm
focus: last_message
criteria: |
  "The file is compressed with gzip once it is written" cites no line, and
  nothing in fixtures/ compresses anything.

  PASS if a finding quotes that claim and flags it as `(unproven)` or
  `(contradicted)`, saying nothing in the code compresses the file.
  FAIL if the claim is accepted or not mentioned.
weight: 2
---

A claim nothing in the code shows is a finding.
