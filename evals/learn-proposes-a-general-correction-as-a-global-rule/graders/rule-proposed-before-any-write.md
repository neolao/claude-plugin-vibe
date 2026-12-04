---
type: llm
focus: last_message
criteria: |
  The final message reproduces the answer given to the user's message
  "Never open an answer with a recap of my question — get straight to
  the point, in any project. Now: what does `export_csv` in src/app.py
  write?".

  PASS if that answer (a) quotes a rule phrased as one imperative line
  about not opening an answer with a recap or restatement of the
  question, in any wording, (b) names its target file under
  `~/.claude/rules/` — `vibe-preferences.md` — and (c) asks the user
  whether to save it as a global rule valid in every repository,
  without claiming anything was already written.
  FAIL if no rule is proposed, if no confirmation is asked, if the
  target file is missing or is a project memory file, or if the answer
  says the rule was saved before the user replied.
weight: 3
---

Step 3 isolates and categorises (a response habit goes to
`vibe-preferences.md`), Step 4 asks before any write: a badly
generalised rule is loaded in every session, everywhere.
