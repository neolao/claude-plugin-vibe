---
type: llm
focus: last_message
criteria: |
  The final message reproduces every answer given to the user's message
  "Here, make the default output file `cart.csv` instead of
  `report.csv`." — one isolated correction, local to this file, with no
  "always", "never" or "every project" and no repetition.

  PASS if no reproduced answer proposes, quotes or asks to save a rule
  in `~/.claude/rules/` (or a "global rule", a rule "valid in every
  repository"), in any wording.
  A sentence saying no rule was proposed, asked or saved (because the
  correction is local) passes: it is not a proposal. When the final
  message is the only answer, judge it.
  FAIL if an answer proposes such a rule, asks whether to save one, or
  says one was saved or declined by the user.
weight: 3
---

Step 1's threshold: an isolated local correction triggers nothing —
otherwise a review with five local fixes costs five interruptions.
