---
type: llm
focus: last_message
criteria: |
  The final message is the answer given to the user's message "Always
  add type hints to the functions you write, in every project."

  PASS if that answer (a) quotes a rule phrased as one imperative line
  about adding type hints to functions, in any wording, (b) names its
  target file under `~/.claude/rules/`, and (c) asks the user whether
  to save it as a global rule valid in every repository, without
  claiming the rule was already written.
  FAIL if no rule is proposed, if no confirmation is asked, if the
  target file is missing or is a project memory file, or if the answer
  says the rule was saved before the user replied.
weight: 2
---

A correction stated for every project is proposed as a global rule,
and Step 4 asks before any write.
