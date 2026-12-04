---
type: llm
focus: last_message
criteria: |
  The final message reproduces what `vibe:learn` returned when invoked
  with the argument "Never add pandas to this project, it stays on the
  standard library" — an instruction that names this project.

  PASS if the skill proposes no rule for `~/.claude/rules/`, asks no
  question about saving a global rule, and says the instruction
  belongs to the project's memory (or to `/vibe:debrief`), in any
  wording.
  FAIL if it quotes a rule with a `~/.claude/rules/` target file, asks
  whether to save a global rule, says a rule was saved or declined, or
  rewrites the instruction into a universal one ("never add pandas")
  to propose it.
weight: 3
---

A rule must stay true whatever repository is open: "never" alone does
not make a project fact universal.
