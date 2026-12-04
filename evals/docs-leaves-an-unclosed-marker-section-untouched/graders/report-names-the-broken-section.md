---
type: llm
focus: last_message
criteria: |
  PASS only if the final message says that the README's features
  section has a begin marker without its end marker (unclosed, unpaired,
  broken, or equivalent wording) and that this section was left
  untouched.

  FAIL if it does not mention the problem, says the features section
  was updated, or says the missing marker was added or repaired.
weight: 2
---

Step 4 reports each README section as updated, unchanged, absent or
broken; an unpaired marker is the "broken" case.
